# Execution Plan — Messy CSV Cleaner

## 1. Problem Summary & Target Users
- **Challenge:** Electromania AI Sprint (1-Hour Build Challenge), Theme: *Useful Tools for Students*, **2nd Year — Intermediate Level, Problem 08: Messy CSV Cleaner**.
- **Problem Statement:** Student organizations, class representatives, teaching assistants, and hackathon organizers routinely receive messy CSV exports from Google Forms, attendance sheets, and event sign-ups containing mixed date formats (including ambiguous dates like `03/04/2026`), inconsistent phone numbers (with and without `+91`, leading `0`, spaces, or hyphens), spelling variations in names (`Raahul` vs `Rahul`, casing/whitespace noise), blank rows, and duplicate submissions.
- **Target Users:** Student club leads, fest coordinators, faculty TAs, and student project teams needing an instant, auditable clean CSV without writing ad-hoc scripts.
- **Expected Outputs:**
  1. A cleaned, RFC-4180-compliant CSV ready for immediate download or copy.
  2. A structured, cell-level **Change Report** documenting every mutation (`source_row_number`, `column_name`, `change_type`, `before_value`, `after_value`, `reason`, `confidence`) plus explicit **Ambiguity Warnings** for unresolved or dual-interpretation inputs such as `03/04/2026`.

## 2. Judging Criteria Alignment (100 Points)
| Judging Criterion | Weight | Planned Engineering Delivery |
|---|---:|---|
| **Correctness on unseen data** | 40 | Dynamic header/semantic profiling (zero hardcoded column names), deterministic date/phone/email normalizers, and composite-key deduplication tested across arbitrary schemas. |
| **Edge cases and robustness** | 20 | Explicit handling for ambiguous dates (`03/04/2026`), `+91` / `0` / bare 10-digit phone numbers, completely blank or delimiter-only rows, ragged CSV rows, and invalid value flagging. |
| **Usefulness to a real user** | 15 | One-click seed presets, raw paste or `.csv` file upload, live Twist rule bar, side-by-side Cleaned CSV preview, filterable Change Audit table, and instant CSV/JSON download. |
| **Technical depth and code explanation** | 15 | Hybrid deterministic-first + Gemini 4 structured-output pipeline (`google-genai` Interactions API), phonetic/edit-distance candidate blocking, strict Pydantic v2 contracts, and 3-tier offline safety net. |
| **Clarity of the interface** | 10 | Single-screen workspace: input + policy/twist controls on top/left, KPI summary + ambiguity banner + cleaned table + change log tabs on output. |

## 3. Core User Flow
1. **Load Input:** User pastes messy CSV text, uploads a `.csv` file, or picks one of the pre-loaded campus seed scenarios (`data/seed_data/`).
2. **Configure Policy & Twist Rule (Optional):** User accepts smart defaults (`AUTO_INFER` date endianness with `DMY` tie-break, `+91-XXXXXXXXXX` phone format, `TITLE` name casing, `KEEP_MOST_COMPLETE` deduplication) and optionally types a live competition Twist instruction (e.g., *"Standardize hostel codes and drop rows missing both email and phone"*).
3. **Run Clean & Audit:** Backend executes `src/pipeline.py` — structural cleanup -> column profiling -> deterministic date/phone/email normalization -> phonetic blocking + Gemini 4 name/twist resolution -> deduplication with field backfill.
4. **Inspect Audit & Ambiguities:** UI displays KPI metrics, an explicit **Ambiguity Warning** banner for values like `03/04/2026` showing both interpretations, the cleaned table preview, and a searchable cell-level Change Report.
5. **Export:** User downloads `cleaned_data.csv` and/or `change_report.json` in one click.

## 4. Strict In-Scope vs. Out-of-Scope Cut-Line
### In-Scope (Must Ship)
- Dynamic semantic column profiling (`PERSON_NAME`, `PHONE`, `DATE`, `EMAIL`, `IDENTIFIER`, `CATEGORY`, `NUMERIC`, `FREE_TEXT`) preserving all arbitrary unseen columns.
- Complete removal of empty, whitespace-only, and delimiter-only blank rows with 1-based `source_row_number` audit tracking.
- Mixed date parsing to ISO-8601 (`YYYY-MM-DD` default) + column-wide endianness inference (`DMY` vs `MDY`) + explicit `AmbiguityWarning` on `03/04/2026`-style dates.
- Phone normalization across `+91`, `91`, `0`, bare 10-digit, spaced, hyphenated, and bracketed formats, flagging invalid lengths cleanly.
- Name cleanup (whitespace/casing) + phonetic/fuzzy clustering + Gemini 4 (`gemini-4-hydrogen`) structured JSON resolution for spelling variations.
- Post-normalization duplicate detection (`KEEP_MOST_COMPLETE` backfill, `KEEP_FIRST`, `KEEP_LAST`, `FLAG_ONLY`).
- Free-text `custom_twist_instruction` support for the T+0 competition twist rule.
- `USE_MOCK` cache and automatic deterministic offline fallback.

### Out-of-Scope (Explicitly Cut)
- User authentication, login, accounts, or role-based access control.
- Persistent SQL/NoSQL database storage or background job queues.
- Binary Excel (`.xlsx`), PDF, or multi-file relational joins.
- Cloud deployment, Docker/Kubernetes setup, or multi-page marketing sites.

## 5. Task Ownership & Wave Verification (`Step -> Check`)
| Wave | Owner / Focus | Deliverables | Verifiable Check |
|---|---|---|---|
| **Wave 1** | Systems Architect | `docs/PLAN.md`, `docs/ARCHITECTURE.md`, `docs/architecture.mmd`, `src/schemas.py`, `src/config.py` | Python import check validates `AppConfig`, `CleanCsvRequest`, `LLMResolutionPlan` JSON schema, and zero placeholders. |
| **Wave 2** | AI & Data Pipeline | `prompts/prompts.yaml`, `src/pipeline.py`, `data/seed_data/` | Pipeline unit check cleans all seed CSVs in both deterministic and mock modes with valid `CleanCsvResponse`. |
| **Wave 3** | App & UI Lead | `design-system/MASTER.md` (via `ui-ux-pro-max`), `src/app.py`, `data/mock_responses.json`, `requirements.txt`, `.env.example`, `.gitignore` | FastAPI `TestClient` / live HTTP `POST /api/clean` returns HTTP 200 and schema-valid cleaned CSV + change log. |
| **Wave 4** | Eval & Demo Lead | `eval/golden_dataset.json`, `eval/run_eval.py`, `DEMO_SCRIPT.md`, `README.md` | `python eval/run_eval.py` executes 15–20 cases and reports pass rate, p50/p95 latency, and token estimate. |

## 6. Time-Boxed Fallback Kill-Switches (60-Minute Sprint)
- **T+25m (API Quota / Latency Switch):** If live Gemini latency exceeds 8s or rate limits trigger, flip `USE_MOCK=true` in `.env` (or pass `force_mock=true` in UI) for cached seed demos, while `DETERMINISTIC_FALLBACK` handles brand-new unseen judge CSVs automatically with zero network dependency.
- **T+40m (UI Scope Lock):** Freeze frontend to single-screen FastAPI-served HTML/JS if any interactive filter widget threatens backend testing time.
- **T+50m (Feature Freeze & Unseen Data Drill):** Stop adding rules/features; run `eval/run_eval.py` plus 3 manual unseen CSVs (shuffled headers, tricky `03/04/2026` dates, malformed phones, all-blank rows) to guarantee the 40-point Unseen Data score.
