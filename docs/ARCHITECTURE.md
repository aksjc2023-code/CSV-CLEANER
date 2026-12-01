# System Architecture — Messy CSV Cleaner

## 1. End-to-End 6-Stage Hybrid Pipeline
To score maximally on **unseen judge data (40%)** and **edge cases (20%)** while preserving strict cell-level auditability, the system avoids feeding entire CSVs to an LLM for raw rewriting. Instead, it uses a **deterministic-first, AI-assisted hybrid pipeline**:

1. **Stage 1 — Ingestion & Structural Hygiene (`src/pipeline.py`):**
   - Strips UTF-8 BOM, sniffs delimiter (`,` / `;` / `\t` / `|`), reads rows via Python's `csv.reader`, and aligns ragged rows (padding short rows or trimming trailing empty overflow cells) to match headers.
   - Assigns an immutable 1-based `source_row_number` (where row 1 is the header and data rows start at 2) so every downstream `ChangeRecord` maps back to the exact line in the user's original CSV.
   - Drops completely blank rows (empty, whitespace-only, or delimiter-only) and logs `ChangeType.BLANK_ROW_REMOVED`.

2. **Stage 2 — Dynamic Semantic Column Profiler & Date Endianness Inference:**
   - Never hardcodes column names (`Name`, `Phone`, `DOB`, etc.). Samples up to `SAMPLE_ROWS_FOR_COLUMN_INFERENCE` (25) non-empty values per column plus header hints to classify each column into `ColumnSemanticType` (`PERSON_NAME`, `PHONE`, `DATE`, `EMAIL`, `IDENTIFIER`, `CATEGORY`, `NUMERIC`, `FREE_TEXT`).
   - For every `DATE` column, scans all slash/dash numeric dates in that column to count unambiguous `DMY` clues (first token `> 12`, e.g., `24/03/2026`) vs `MDY` clues (second token `> 12`, e.g., `03/24/2026`), setting `ColumnProfile.inferred_date_order` before touching any single cell.

3. **Stage 3 — Deterministic Cell Normalizers (Exact & Auditable):**
   - **Dates:** Parses ISO (`2026-04-03`), named months (`3 Apr 2026`, `April 3, 2026`), dotted (`03.04.2026`), and numeric slash/dash dates (`03/04/2026`) into `policy.target_date_format` (`%Y-%m-%d` default). Whenever both first two numeric components are `<= 12` (such as `03/04/2026`), it resolves using the inferred column endianness (or `DMY` default on ties), records `ChangeType.AMBIGUOUS_DATE_RESOLVED`, and emits an `AmbiguityWarning` containing both candidate dates (`2026-04-03` vs `2026-03-04`) and the resolution basis.
   - **Phone Numbers:** Strips whitespace, parentheses, dots, and hyphens; handles `+91`, `0091`, `91`, and leading `0` prefixes on 10-digit Indian mobile numbers (`[6-9]\d{9}`), formatting to `policy.phone_format` (`+91-XXXXXXXXXX` default). Preserves valid non-Indian E.164 numbers (`+1...`, `+44...`) cleanly and flags impossible lengths (`INVALID_VALUE_FLAGGED`) rather than corrupting data.
   - **Emails & General Whitespace:** Collapses multi-spaces, trims leading/trailing whitespace, and lowercases valid email addresses.

4. **Stage 4 — State & Candidate Blocking Strategy (Token-Bounded Retrieval):**
   - Sending 500+ raw rows to an LLM risks token truncation and silent cell hallucination. Instead, the pipeline builds a compact **Phonetic & Edit-Similarity Blocking Index** over `PERSON_NAME` columns (and optionally `CATEGORY` columns):
     - Computes a normalized phonetic skeleton (collapsing doubled vowels/consonants like `aa -> a`, `ee -> i`, `oo -> u`, `ph -> f`, `sh -> s`, plus sorted token forms) and groups variants whose `difflib.SequenceMatcher` ratio meets `NAME_SIMILARITY_THRESHOLD` (`0.80`).
     - Packs only ambiguous clusters (`len(variants) > 1`, capped at `MAX_CANDIDATE_CLUSTERS_PER_CALL = 40`) with variant frequency counts into `NameClusterCandidate` objects.
   - When `policy.custom_twist_instruction` is provided, packs a bounded schema summary + sample rows (`MAX_TWIST_SAMPLE_ROWS = 150`) alongside the Twist rule.

5. **Stage 5 — Gemini Interactions API Orchestration (`google-genai >= 3.5.0`):**
   - Loads versioned system instructions, task templates, and curated few-shot examples from `prompts/prompts.yaml`.
   - Calls `client.interactions.create(...)` with `response_format={"type": "text", "mime_type": "application/json", "schema": LLMResolutionPlan.model_json_schema()}` so Gemini returns strictly typed `NameClusterResolution` and `TwistCellPatch` items.
   - Every proposed patch is validated against `LLMResolutionPlan` and cross-checked so an LLM cannot invent non-existent `source_row_number` or `column_name` targets.

6. **Stage 6 — Post-Normalization Deduplication & Audit Compiler:**
   - Re-indexes rows after name canonicalization and builds composite identity keys (normalized email, normalized phone, or normalized name + secondary identifier).
   - Under `KEEP_MOST_COMPLETE`, selects the richest row as survivor, backfills any missing cells from duplicate rows (`ChangeType.DUPLICATE_FIELD_BACKFILLED`), removes redundant duplicates (`ChangeType.DUPLICATE_ROW_REMOVED`), and compiles `CleanCsvResponse` with serialized CSV, `ChangeRecord` list, `AmbiguityWarning` list, and `CleaningSummaryMetrics`.

## 2. Model Routing & Selection Rationale
| Role | Model / Engine | Rationale (Latency vs. Reasoning Trade-Off) |
|---|---|---|
| **Primary Reasoning** | `gemini-4-hydrogen` | Fast, balanced frontier model with strong JSON Schema adherence for Indian/global name variant disambiguation and dynamic Twist rule patching. |
| **Fast Fallback** | `gemini-3.5-flash-lite` | Sub-second fallback triggered automatically when `gemini-4-hydrogen` hits rate limits (`429`) or transient server errors (`503`). |
| **Complex Twist Escalation** | `gemini-4-argon` | Available when `custom_twist_instruction` contains multi-step cross-column conditional logic requiring deeper reasoning. |
| **Offline Deterministic Engine** | Local Python resolver | `0 ms` network latency; selects highest-frequency / cleanest-casing variant per phonetic cluster and executes common deterministic twist patterns if offline. |

> **API Configuration Note:** Per the Gemini Interactions API specification for Gemini 4 and Gemini 3.6+ models, `build_generation_config()` passes `max_output_tokens` and omits deprecated sampling parameters (`temperature`, `top_p`, `top_k`) for `gemini-4-*` models while retaining `DEFAULT_TEMPERATURE = 0.0` for `3.5`-tier fallbacks.

## 3. Three-Tier Error Recovery & Live-Demo Safety Net
1. **Tier 1 (`USE_MOCK=true` or `force_mock=true`):** Serves pre-verified, schema-valid responses from `data/mock_responses.json` matched by `scenario_id` or normalized SHA-256 `(raw_csv + policy)` hash (`ExecutionMode.MOCK_CACHE`).
2. **Tier 2 (Live Gemini with Bounded Retries):** Executes `gemini-4-hydrogen` with up to `MAX_API_RETRIES` (2) and exponential backoff (`RETRY_BACKOFF_SECONDS = 0.75`), falling back to `gemini-3.5-flash-lite` on transient failures (`ExecutionMode.LIVE_GEMINI`).
3. **Tier 3 (Automatic Deterministic Fallback):** If `GEMINI_API_KEY` is missing, the API times out (`API_TIMEOUT_SECONDS = 18.0`), or JSON validation fails after retries on an unseen judge CSV, the pipeline transparently falls back to the local phonetic/frequency canonicalizer (`ExecutionMode.DETERMINISTIC_FALLBACK`) so live judge evaluations never crash or return empty errors.
