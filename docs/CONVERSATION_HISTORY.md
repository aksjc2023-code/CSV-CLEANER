# CleanCSV — Development Conversation History

Full user/assistant dialogue from building the Messy CSV Cleaner with Antigravity. Tool calls, raw command output, and internal reasoning are omitted; API keys are redacted.

---

## Turn 1 — User  
*2026-12-01T09:04:50Z*

Initialize this project workspace with my global sprint & UI skill-routing rules before we start coding.

### Step 1: Verify Global Skills Access
- Confirm my global skills are discoverable in this session (`gravitas`, `karpathy-guidelines`, `python-patterns`, `deslop`, `deslop-ui`, `systematic-debugging`, `agent-shield`, `diagram-design`, `good-readme`, `humanizer`, `impeccable`, `vercel-react-best-practices`, `web-design-guidelines`, `backend-patterns`, `supabase-postgres-best-practices`, `better-auth-best-practices`, `agent-browser`, `web-quality-audit`, `ui-ux-pro-max`, `shadcn`, `taste-skill`, `magic-ui`).
- If any skill is missing from global discovery, copy its folder from `~/.agents/skills/` into `.agents/skills/` in this workspace.

### Step 2: Create Workspace Task-Routing Rules
Create `.agents/rules/sprint-skill-routing.md` with the routing table below. Never load all skills simultaneously—activate ONLY the `SKILL.md` files mapped to the active task:

- **Planning, Specs & Scope (`gravitas`, `karpathy-guidelines`)**: Surface assumptions first, lock the smallest working MVP, and define verifiable `Step -> Check` acceptance criteria before writing code.
- **Design System & Visual Direction (`ui-ux-pro-max`, `taste-skill`)**: Before building any UI, run `ui-ux-pro-max`'s `scripts/search.py` with `--design-system --persist` to generate `design-system/MASTER.md` (palette, font pairing, layout pattern, and anti-patterns) and reuse it across every page.
- **UI Components, Motion & Polish (`shadcn`, `magic-ui`, `impeccable`, `deslop-ui`)**: Build components with `shadcn` patterns, add selective hero/CTA motion via `magic-ui`, enforce typography and contrast via `impeccable`, and strictly block AI UI clichés (eyebrow tags, random accent bars, fake status pills, nested card bloat) via `deslop-ui`.
- **Frontend Architecture (`vercel-react-best-practices`, `karpathy-guidelines`)**: Eliminate request waterfalls, bundle bloat, and unnecessary client re-renders.
- **Database & Schema (`supabase-postgres-best-practices`, `karpathy-guidelines`)**: Model normalized tables, composite indexes, and Row-Level Security (RLS) policies.
- **Auth & Access Control (`better-auth-best-practices`, `agent-shield`)**: Implement OAuth/session flows and RBAC without custom auth boilerplate or exposed secrets.
- **Backend, APIs & AI Pipelines (`backend-patterns`, `python-patterns`, `karpathy-guidelines`)**: Build clean service/repository layers, typed contracts, async pipelines, and modern idiomatic Python/TS without verbose legacy wrappers.
- **Debugging &

### Assistant

### Step 1: Global Skills Verification

Out of the 22 listed skills:

- **20 are globally discoverable** in this session (via `C:\Users\ankit\.gemini\config\skills\`):
  `gravitas`, `karpathy-guidelines`, `python-patterns`, `deslop`, `deslop-ui`, `systematic-debugging`, `diagram-design`, `good-readme`, `humanizer`, `impeccable`, `vercel-react-best-practices`, `web-design-guidelines`, `backend-patterns`, `supabase-postgres-best-practices`, `better-auth-best-practices`, `agent-browser`, `web-quality-audit`, `ui-ux-pro-max`, `shadcn`, `magic-ui`.
- **`taste-skill` vs. `design-taste-frontend`**: No folder named `taste-skill` was found globally or in `C:\Users\ankit\.agents\skills\`, but `design-taste-frontend` ([SKILL.md](file:///C:/Users/ankit/.gemini/config/skills/design-taste-frontend/SKILL.md), described as `tasteskill 2.5.1, the anti-slop frontend skill`) is globally discoverable.
- **`agent-shield` is missing**: Not found in global discovery (`~/.gemini/config/skills`), `~/.agents/skills/`, or `~/.claude`, `~/.codex`, `~/.cursor`, so it could not be copied into `.agents/skills/`.

---

### Step 2: Workspace Task-Routing Rules (Partial — Prompt Truncated)

I created [sprint-skill-routing.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.agents/rules/sprint-skill-routing.md) with the 7 complete routing rules from your message.

Your prompt cut off at `- **Debugging &`. Please share:
1. The remainder of your routing rules (from `- **Debugging &` onward) and any additional steps so I can finish [sprint-skill-routing.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.agents/rules/sprint-skill-routing.md).
2. Whether `taste-skill` in the rules should be updated to `design-taste-frontend`, and whether `agent-shield` lives in another path or should be removed from the rule.

---

## Turn 2 — User  
*2026-12-01T09:06:11Z*

i am making the messy csv cleaner file use the agents as you seem fit and generate the required files 

Act as a Principal AI Systems Architect and Hackathon Engineering Lead. Analyze all attached PDFs, images, wireframes, and notes thoroughly to extract the problem statement, target users, judging criteria, required tech stack, data inputs, and expected outputs.

Your job is to build the complete, production-ready repository for this AI sprint project across 4 sequential waves.

### Strict Engineering Rules
1. **Zero Placeholders:** Never write `# TODO`, `// TODO`, `pass`, `...`, or stubbed functions. Every file must be 100% complete, runnable, and directly tailored to the attached project specifications.
2. **Clean Idiomatic Code:** Write modern, concise, well-structured code without bloated boilerplate or redundant inline comments. If the attachments specify Python or TypeScript/Next.js, use that exact stack; otherwise default to Python (FastAPI + Pydantic v2) for backend/AI pipelines and clean HTML/JS or React for UI.
3. **Single Source of Truth:**
   - All data structures and API payloads must be defined once in `src/schemas.*` and strictly imported everywhere else.
   - All model IDs, temperatures, token limits, retrieval parameters, and a `USE_MOCK` boolean flag must live in `src/config.*`.
   - All system instructions, prompt templates, and few-shot examples must live in `prompts/prompts.yaml`—never hardcoded inside application logic.
4. **Live-Demo Safety Net:** `src/pipeline.*` must support the `USE_MOCK` flag from `src/config.*` (and automatic fallback on API timeout/rate-limit) to serve schema-valid responses from `data/mock_responses.json`.
5. **Wave Execution Protocol:** Output complete file paths and full code blocks for **Wave 1 only** right now. At the end of each wave, briefly list what was created and wait for me to reply **"next"** (or request edits) before generating the next wave.

---

### Repository Blueprint & Wave Schedule

#### Wave 1 — Blueprint & Strict Contracts (Execute Now)
First, state any brief architectural assumptions inferred from the attachments, then generate:
1. `docs/PLAN.md` — Problem summary, core user flow, strict **In-Scope vs. Out-of-Scope** cut-line, task ownership breakdown, and time-boxed fallback kill-switches.
2. `docs/ARCHITECTURE.md` — End-to-end system flow, model routing/selection rationale (latency vs. reasoning trade-offs), state/retrieval strategy, and error-recovery mechanisms.
3. `docs/architecture.mmd` — Clean Mermaid flowchart (`flowchart TD`) showing user inputs, orchestration, tools/retrieval, models, validation guardrails, and UI output.
4. `src/schemas.py` (or `.ts`) — Strict Pydantic v2 / Zod schemas for raw inputs, intermediate agent/tool states, and final structured outputs.
5. `src/config.py` (or `.ts`) — Environment loader, model IDs, generation parameters, retrieval constants, and `USE_MOCK` toggle.

#### Wave 2 — Prompts, Core AI Engine & Seed Data (Wait for "next")
6. `prompts/prompts.yaml` — Versioned system prompt, task prompt templates with explicit variables, and 2–3 curated domain-specific few-shot examples.
7. `src/pipeline.py` (or `.ts`) — Complete AI orchestration workflow importing `config`, `schemas`, and `prompts.yaml`, including tool/retrieval functions, structured output validation, retries, and `USE_MOCK` fallback handling.
8. `data/seed_data/` — 3 to 5 realistic, domain-accurate sample input files/records ready to test immediately.

#### Wave 3 — App Entrypoint, Mock Cache & Environment (Wait for "next")
9. `src/app.py` (or `.ts`) — Complete API server and/or interactive frontend entrypoint wired to `src/pipeline.*` with pre-loaded seed data selectors.
10. `data/mock_responses.json` — Pre-computed, schema-valid outputs corresponding directly to every scenario in `data/seed_data/`.
11. `requirements.txt` (or `package.json`) — Pinned, conflict-free dependencies.
12. `.env.example` — All required API keys and environment variables with clear placeholder names.
13. `.gitignore` — Excludes `.env`, virtual environments, `node_modules`, caches, and large local artifacts.

#### Wave 4 — Automated Evals & Judge Submission Kit (Wait for "next")
14. `eval/golden_dataset.json` — 15 to 20 test cases covering standard workflows, ambiguous edge cases, and adversarial/out-of-scope inputs with expected assertions.
15. `eval/run_eval.py` (or `.ts`) — Automated evaluation runner executing `pipeline.*` against `golden_dataset.json` and printing accuracy/pass rate, p50/p95 latency, and token estimates.
16. `DEMO_SCRIPT.md` — Exact click-by-click live demo walkthrough with copy-pasteable prompts, expected wait times, speaker talking points, and offline fallback instructions.
17. `README.md` — Judge-facing overview: one-sentence hook, embedded Mermaid diagram from `docs/architecture.mmd`, key architectural highlights, evaluation benchmark table, and 3-step local quickstart.

Begin **Wave 1** now using the attached project details.

---

## Turn 3 — User  
*2026-12-01T09:15:26Z*

give the step by step plan explain in concise hinglish also use flowchart to make it simple , tell the tech stack we are using

### Assistant

Ye raha **Messy CSV Cleaner** (Electromania AI Sprint — Problem #08) ka simple, step-by-step plan Hinglish mein.

---

### Core Idea (Judges ka 40% Unseen Data + Twist kaise jeetenge?)
Sirf LLM pe depend karenge toh hallucination ya row-drop ka risk rahega. Isliye hum **Hybrid Engine (Deterministic Rules + Gemini AI)** banayenge:
- **Deterministic Layer:** Blank rows, phone normalization (`+91` / without `+91` / spaces / dashes), mixed + ambiguous dates (`03/04/2026`), aur exact/near duplicate rows ko 100% accurately handle karega.
- **Gemini AI Layer (`google-genai` Structured Outputs):** Spelling variations in names (e.g. `Aarav Shrama` vs `Aarav Sharma`), tricky column detection, aur **Sprint Twist** (koi bhi extra rule jo judge live de) ko clean JSON schema mein resolve karega — plus har change ka exact audit report banega.
- **Demo Safety Net:** Agar live demo mein API slow ya down ho, toh `USE_MOCK` / auto-fallback se `mock_responses.json` + deterministic engine bina crash hue result dega.

---

### System Flowchart

```mermaid
flowchart TD
    A["User Input: CSV Upload / Paste / Seed Preset + Options"] --> B["CSV Parser & Profiler (Encoding, Blank Rows, Column Type Detection)"]
    B --> C["Deterministic Cleaner (Dates, +91 Phones, Whitespace, Case)"]
    C --> D{"Ambiguous Cases? (Name Typos, 03/04 Dates, Live Twist Rule)"}
    D -- "No" --> G["Deduplicator (Exact + Normalized Near-Duplicates)"]
    D -- "Yes & Live Mode" --> E["Gemini 4 Hydrogen (Interactions API + Structured JSON)"]
    D -- "Yes & USE_MOCK / Timeout" --> F["Deterministic Fuzzy + Mock Fallback"]
    E --> H["Pydantic v2 Guardrail & Audit Validator"]
    F --> H
    H --> G
    G --> I["Outputs: Cleaned CSV + Row-by-Row Change Report + Ambiguity Flags"]
    I --> J["Single-Page Web UI (Diff Table, Summary Stats, One-Click Export)"]
```

---

### Tech Stack

| Layer | Technology | Kyun choose kiya? |
|---|---|---|
| **Language** | Python 3.14 | Fast CSV/data logic + easy to explain to judges |
| **Backend API** | FastAPI + Uvicorn | Lightweight, async, instant OpenAPI docs |
| **Contracts / Validation** | Pydantic v2 (`src/schemas.py`) | Strict schema validation, zero bad payloads |
| **AI SDK & Model** | `google-genai` (`gemini-4-hydrogen` via Interactions API) | Fast structured JSON output for name clustering & live twist rules |
| **Prompt & Config** | `prompts/prompts.yaml` + `src/config.py` (`python-dotenv`) | Single source of truth, zero hardcoded prompts/keys |
| **Frontend UI** | Clean Single-Page HTML + Tailwind CDN + Vanilla JS | Zero build-step friction, instant demo load, clean diff & CSV download |
| **Testing & Eval** | `eval/golden_dataset.json` + `eval/run_eval.py` | Unseen edge cases, accuracy %, aur p50/p95 latency verify karne ke liye |

---

### Step-by-Step Build Plan (4 Waves)

1. **Wave 1 — Blueprint & Strict Contracts**
   - `docs/PLAN.md` (Scope cut-line, twist strategy, fallback kill-switches)
   - `docs/ARCHITECTURE.md` & `docs/architecture.mmd` (System design + Mermaid flow)
   - `src/schemas.py` (Input config, cell-change audit logs, ambiguity flags, cleaned output schemas)
   - `src/config.py` (Env vars, model IDs, thresholds, `USE_MOCK` flag)
2. **Wave 2 — Prompts, Hybrid Cleaning Pipeline & Seed Data**
   - `prompts/prompts.yaml` (System prompt + few-shot examples for name spelling clustering & custom twist rules)
   - `src/pipeline.py` (Full cleaner: blank rows -> column profiler -> date disambiguator -> `+91` phone normalizer -> Gemini/fuzzy name resolver -> deduplicator -> full change report)
   - `data/seed_data/` (4–5 realistic messy student/event CSV files with edge cases)
3. **Wave 3 — Web App, Mock Cache & Setup Files**
   - `src/app.py` (FastAPI server + clean single-page UI with preset CSV loader, live twist rule box, diff view, and CSV/JSON export)
   - `data/mock_responses.json`, `requirements.txt`, `.env.example`, `.gitignore`
4. **Wave 4 — Automated Evals & Judge Submission Kit**
   - `eval/golden_dataset.json` (15–20 edge-case tests: `03/04/2026`, missing `+91`, blank rows, typos, duplicates, malformed CSVs)
   - `eval/run_eval.py` (Pass rate + latency benchmark runner)
   - `DEMO_SCRIPT.md` & `README.md` (Judge-ready walkthrough + quickstart)

---

Kya hum **Wave 1** generate karna start karein? (Ya koi tech stack / feature change chahiye pehle?)

### Assistant

### Architectural Assumptions (Extracted from Electromania AI Sprint PDF)
- **Target Challenge:** Electromania AI Sprint (1-Hour Build Challenge, Theme: *Useful Tools for Students*), **2nd Year — Intermediate Level, Problem 08: Messy CSV Cleaner**.
- **Scope & Judging Priorities:** Single-screen tool with no login, database, or cloud deployment needed. Judging weights **Correctness on unseen data (40%)** and **Edge cases & robustness (20%)** highest—meaning column headers cannot be hardcoded, completely blank rows must be removed, ambiguous dates like `03/04/2026` must be resolved and flagged transparently, and phone numbers with/without `+91` must normalize cleanly.
- **Live Twist Rule Readiness:** Because a new rule is announced when the clock starts, `CleaningPolicy` exposes configurable toggles alongside a free-text `custom_twist_instruction` field.
- **Tech Stack:** Python (`3.14.0` verified in environment), FastAPI + Pydantic v2 (`2.12.5`), official `google-genai` Interactions API (`gemini-4-hydrogen` primary, `gemini-3.5-flash-lite` fast fallback, `gemini-4-argon` complex twist escalation), plus a deterministic offline fallback and `USE_MOCK` cache safety net. Note that Gemini 4 ignores/deprecates sampling parameters (`temperature`, `top_p`, `top_k`), so `build_generation_config()` omits `temperature` for `gemini-4-*` models while preserving `DEFAULT_TEMPERATURE = 0.0` in `src/config.py`.

---

### Wave 1 Files Created

#### 1. [docs/PLAN.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/PLAN.md)
```markdown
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
```

#### 2. [docs/ARCHITECTURE.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/ARCHITECTURE.md)
```markdown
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
```

#### 3. [docs/architecture.mmd](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/architecture.mmd)
```mermaid
flowchart TD
    U["User or Judge Input (CSV Upload, Raw Text, or Seed Preset + Optional Twist Rule)"] --> P["Orchestrator (src/pipeline.py)"]
    P --> S1["Stage 1: Delimiter Sniff, Row Indexing, and Blank Row Removal"]
    S1 --> S2["Stage 2: Dynamic Semantic Column Profiler and DMY/MDY Endianness Detector"]
    S2 --> S3["Stage 3: Deterministic Normalizers (Dates, Ambiguity Check, +91 Phones, Emails)"]
    S3 --> S4["Stage 4: Phonetic and Edit-Distance Candidate Blocking Index"]
    S4 --> R{"USE_MOCK or Cache Match?"}
    R -- "Yes (Seed or Hash Hit)" --> MC["Mock Cache Store (data/mock_responses.json)"]
    R -- "No (Live or Unseen CSV)" --> G1["Primary Model: gemini-4-hydrogen (Prompts from prompts/prompts.yaml)"]
    G1 -- "Timeout or 429 Error" --> G2["Fallback Model: gemini-3.5-flash-lite"]
    G2 -- "Offline or Failure" --> DF["Local Deterministic Phonetic and Twist Fallback"]
    G1 -- "Structured JSON" --> V["Stage 5: Pydantic v2 Guardrails (src/schemas.py LLMResolutionPlan)"]
    G2 -- "Structured JSON" --> V
    MC --> OUT
    DF --> S6
    V --> S6["Stage 6: Name Canonicalization, Twist Patching, and Composite Deduplication"]
    S6 --> OUT["CleanCsvResponse (Cleaned CSV, Cell-Level ChangeReport, AmbiguityWarnings, Metrics)"]
    OUT --> UI["Single-Screen FastAPI Web UI and Downloadable CSV / Audit JSON"]
```

#### 4. [src/schemas.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/schemas.py)
```python
"""Single-source-of-truth Pydantic v2 contracts for Messy CSV Cleaner."""

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class StrictSchema(BaseModel):
    """Base model forbidding unexpected fields while preserving exact string inputs."""

    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
        str_strip_whitespace=False,
    )


class LLMOutputSchema(BaseModel):
    """Base model for Gemini structured JSON output without additionalProperties keys."""

    model_config = ConfigDict(
        extra="ignore",
        populate_by_name=True,
        str_strip_whitespace=False,
    )


class DateOrderPreference(StrEnum):
    """Supported date endianness resolution strategies."""

    AUTO_INFER = "AUTO_INFER"
    DMY = "DMY"
    MDY = "MDY"
    YMD = "YMD"


class PhoneOutputFormat(StrEnum):
    """Canonical phone formatting styles."""

    E164_HYPHEN = "E164_HYPHEN"
    E164 = "E164"
    LOCAL_10 = "LOCAL_10"


class NameCaseStyle(StrEnum):
    """Canonical casing rules for person names."""

    TITLE = "TITLE"
    UPPER = "UPPER"
    LOWER = "LOWER"


class DedupStrategy(StrEnum):
    """Deduplication conflict resolution policies."""

    KEEP_MOST_COMPLETE = "KEEP_MOST_COMPLETE"
    KEEP_FIRST = "KEEP_FIRST"
    KEEP_LAST = "KEEP_LAST"
    FLAG_ONLY = "FLAG_ONLY"


class ColumnSemanticType(StrEnum):
    """Inferred semantic roles for dynamically discovered CSV columns."""

    PERSON_NAME = "PERSON_NAME"
    PHONE = "PHONE"
    DATE = "DATE"
    EMAIL = "EMAIL"
    IDENTIFIER = "IDENTIFIER"
    CATEGORY = "CATEGORY"
    NUMERIC = "NUMERIC"
    FREE_TEXT = "FREE_TEXT"


class ChangeType(StrEnum):
    """Granular audit categories recorded in the cell-level change report."""

    BLANK_ROW_REMOVED = "BLANK_ROW_REMOVED"
    DUPLICATE_ROW_REMOVED = "DUPLICATE_ROW_REMOVED"
    DUPLICATE_FIELD_BACKFILLED = "DUPLICATE_FIELD_BACKFILLED"
    DATE_NORMALIZED = "DATE_NORMALIZED"
    AMBIGUOUS_DATE_RESOLVED = "AMBIGUOUS_DATE_RESOLVED"
    PHONE_NORMALIZED = "PHONE_NORMALIZED"
    NAME_CASE_WHITESPACE_FIXED = "NAME_CASE_WHITESPACE_FIXED"
    NAME_SPELLING_CANONICALIZED = "NAME_SPELLING_CANONICALIZED"
    EMAIL_NORMALIZED = "EMAIL_NORMALIZED"
    WHITESPACE_TRIMMED = "WHITESPACE_TRIMMED"
    TWIST_RULE_APPLIED = "TWIST_RULE_APPLIED"
    INVALID_VALUE_FLAGGED = "INVALID_VALUE_FLAGGED"


class ExecutionMode(StrEnum):
    """Runtime execution mode reported on every response."""

    LIVE_GEMINI = "LIVE_GEMINI"
    MOCK_CACHE = "MOCK_CACHE"
    DETERMINISTIC_FALLBACK = "DETERMINISTIC_FALLBACK"


class ConfidenceLevel(StrEnum):
    """Confidence tier assigned to automated normalizations and AI merges."""

    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class CleaningPolicy(StrictSchema):
    """Configurable cleaning rules including the live competition twist directive."""

    date_order: DateOrderPreference = Field(
        default=DateOrderPreference.AUTO_INFER,
        description="Preferred date order when both day and month could fit.",
    )
    ambiguous_date_tie_breaker: Literal["DMY", "MDY"] = Field(
        default="DMY",
        description="Fallback order when column inference finds no unambiguous clue.",
    )
    target_date_format: str = Field(
        default="%Y-%m-%d",
        min_length=2,
        max_length=32,
        description="Python strftime format string for normalized dates.",
    )
    phone_format: PhoneOutputFormat = Field(
        default=PhoneOutputFormat.E164_HYPHEN,
        description="Target formatting style for normalized phone numbers.",
    )
    default_country_code: str = Field(
        default="+91",
        min_length=2,
        max_length=5,
        description="Country code applied to bare 10-digit local phone numbers.",
    )
    name_case: NameCaseStyle = Field(
        default=NameCaseStyle.TITLE,
        description="Canonical letter casing applied to person name columns.",
    )
    dedup_strategy: DedupStrategy = Field(
        default=DedupStrategy.KEEP_MOST_COMPLETE,
        description="How duplicate records are merged or pruned after normalization.",
    )
    drop_blank_rows: bool = Field(
        default=True,
        description="Remove rows whose cells are completely empty or whitespace.",
    )
    enable_ai_name_merge: bool = Field(
        default=True,
        description="Enable AI disambiguation for fuzzy/phonetic name clusters.",
    )
    custom_twist_instruction: str | None = Field(
        default=None,
        max_length=800,
        description="Optional natural-language twist rule announced at sprint kickoff.",
    )

    @field_validator("default_country_code")
    @classmethod
    def validate_country_code(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned.startswith("+") or not cleaned[1:].isdigit():
            raise ValueError("default_country_code must start with '+' followed by digits")
        return cleaned


class CleanCsvRequest(StrictSchema):
    """API and pipeline input payload for cleaning a messy CSV."""

    raw_csv: str = Field(
        min_length=1,
        description="Raw CSV text content including header row.",
    )
    scenario_id: str | None = Field(
        default=None,
        max_length=80,
        description="Optional seed scenario identifier for deterministic mock matching.",
    )
    policy: CleaningPolicy = Field(
        default_factory=CleaningPolicy,
        description="Rule configuration and optional live twist instruction.",
    )
    force_mock: bool = Field(
        default=False,
        description="Force mock cache lookup regardless of global USE_MOCK setting.",
    )

    @field_validator("raw_csv")
    @classmethod
    def validate_non_empty_csv(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("raw_csv cannot be empty or whitespace only")
        return value


class IndexedRow(StrictSchema):
    """Internal representation preserving original 1-based CSV row numbers."""

    source_row_number: int = Field(
        ge=2,
        description="1-based line number in the original CSV (header is row 1).",
    )
    values: dict[str, str] = Field(
        default_factory=dict,
        description="Mapping from column header to current cell string.",
    )


class ColumnProfile(StrictSchema):
    """Semantic profile and date endianness metadata for one CSV column."""

    column_name: str = Field(min_length=1, description="Header name of the column.")
    semantic_type: ColumnSemanticType = Field(
        description="Detected semantic role for routing normalizers.",
    )
    inferred_date_order: Literal["DMY", "MDY", "YMD"] | None = Field(
        default=None,
        description="Column-wide inferred date endianness for DATE columns.",
    )
    non_empty_count: int = Field(
        ge=0,
        description="Count of non-empty values observed in non-blank rows.",
    )
    sample_values: list[str] = Field(
        default_factory=list,
        description="Representative sample values inspected during profiling.",
    )


class VariantCountItem(StrictSchema):
    """Observed surface variant and occurrence frequency inside a candidate cluster."""

    variant: str = Field(min_length=1, description="Observed normalized-case variant.")
    count: int = Field(ge=1, description="Occurrence count across non-blank rows.")


class NameClusterCandidate(StrictSchema):
    """Compact phonetic/edit-distance cluster sent to Gemini for disambiguation."""

    cluster_id: str = Field(min_length=1, description="Deterministic cluster identifier.")
    column_name: str = Field(min_length=1, description="Source column header.")
    variants: list[VariantCountItem] = Field(
        min_length=2,
        description="Two or more candidate spelling variants in this cluster.",
    )
    phonetic_key: str = Field(min_length=1, description="Phonetic blocking signature.")
    suggested_canonical: str = Field(
        min_length=1,
        description="Deterministic frequency-weighted canonical candidate.",
    )


class VariantMappingItem(LLMOutputSchema):
    """Explicit mapping from an observed variant string to its canonical spelling."""

    raw_variant: str = Field(min_length=1, description="Original variant from cluster.")
    canonical_name: str = Field(min_length=1, description="Chosen canonical name.")


class NameClusterResolution(LLMOutputSchema):
    """Structured AI decision for a single phonetic name cluster."""

    cluster_id: str = Field(min_length=1, description="Matching cluster_id from prompt.")
    should_merge: bool = Field(
        description="True only when variants refer to the same person or spelling typo.",
    )
    canonical_name: str = Field(
        min_length=1,
        description="Preferred canonical spelling when should_merge is True.",
    )
    mappings: list[VariantMappingItem] = Field(
        default_factory=list,
        description="Explicit per-variant replacement pairs.",
    )
    confidence: ConfidenceLevel = Field(description="Confidence level of the merge.")
    rationale: str = Field(min_length=1, description="Short reason for audit log.")


class TwistCellPatch(LLMOutputSchema):
    """Structured cell or row mutation produced for a custom twist instruction."""

    source_row_number: int = Field(
        ge=2,
        description="1-based source row number in original CSV.",
    )
    column_name: str = Field(
        min_length=1,
        description="Target column name or '__ROW__' when dropping a row.",
    )
    new_value: str = Field(description="Replacement value for the target cell.")
    drop_row: bool = Field(
        default=False,
        description="Set True when the twist rule requires removing this row.",
    )
    reason: str = Field(min_length=1, description="Explanation recorded in change log.")


class LLMResolutionPlan(LLMOutputSchema):
    """Top-level JSON Schema enforced on Gemini Interactions API responses."""

    name_resolutions: list[NameClusterResolution] = Field(
        default_factory=list,
        description="Decisions for each candidate name cluster.",
    )
    twist_patches: list[TwistCellPatch] = Field(
        default_factory=list,
        description="Cell updates or row drops required by custom_twist_instruction.",
    )
    global_notes: str = Field(
        default="",
        description="Brief summary of applied disambiguation or twist logic.",
    )


class ChangeRecord(StrictSchema):
    """Single auditable change event emitted in the Change Report."""

    change_id: str = Field(min_length=1, description="Sequential audit ID (e.g. CHG-0001).")
    source_row_number: int = Field(
        ge=2,
        description="1-based row number from original CSV.",
    )
    column_name: str = Field(
        min_length=1,
        description="Affected column name or '__ROW__' for row-level actions.",
    )
    change_type: ChangeType = Field(description="Categorized change classification.")
    before_value: str = Field(description="Original value prior to this change.")
    after_value: str = Field(description="Resulting value after this change (or '[REMOVED]').")
    reason: str = Field(min_length=1, description="Human-readable justification.")
    confidence: ConfidenceLevel = Field(
        default=ConfidenceLevel.HIGH,
        description="Confidence in the correctness of this transformation.",
    )
    matched_source_row: int | None = Field(
        default=None,
        ge=2,
        description="Surviving row number when merging/removing a duplicate row.",
    )


class AmbiguityWarning(StrictSchema):
    """Explicit disclosure for dual-interpretation values such as 03/04/2026."""

    source_row_number: int = Field(ge=2, description="1-based row number in original CSV.")
    column_name: str = Field(min_length=1, description="Column containing ambiguous value.")
    raw_value: str = Field(min_length=1, description="Original ambiguous cell text.")
    resolved_value: str = Field(min_length=1, description="Chosen canonical output value.")
    alternative_interpretations: list[str] = Field(
        min_length=1,
        description="Other valid interpretations discarded during resolution.",
    )
    resolution_basis: str = Field(
        min_length=1,
        description="Rule or column-level evidence used to pick resolved_value.",
    )


class CleaningSummaryMetrics(StrictSchema):
    """Aggregate KPI counts and telemetry returned alongside the cleaned CSV."""

    raw_row_count: int = Field(ge=0, description="Total data rows in original CSV.")
    cleaned_row_count: int = Field(ge=0, description="Data rows remaining after cleaning.")
    blank_rows_removed: int = Field(ge=0, description="Empty/whitespace rows dropped.")
    duplicate_rows_removed: int = Field(ge=0, description="Duplicate rows removed.")
    dates_normalized: int = Field(ge=0, description="Total date cells normalized.")
    ambiguous_dates_resolved: int = Field(
        ge=0,
        description="Ambiguous date cells resolved with explicit warnings.",
    )
    phones_normalized: int = Field(ge=0, description="Phone cells reformatted.")
    names_canonicalized: int = Field(
        ge=0,
        description="Name cells fixed for casing, spacing, or spelling variations.",
    )
    twist_actions_applied: int = Field(
        ge=0,
        description="Mutations applied from custom_twist_instruction.",
    )
    invalid_values_flagged: int = Field(
        ge=0,
        description="Malformed values flagged without destructive guessing.",
    )
    total_changes: int = Field(ge=0, description="Total entries in changes list.")
    latency_ms: float = Field(ge=0.0, description="End-to-end execution duration in ms.")
    estimated_input_tokens: int = Field(ge=0, description="Estimated LLM input tokens.")
    estimated_output_tokens: int = Field(ge=0, description="Estimated LLM output tokens.")


class CleanCsvResponse(StrictSchema):
    """Complete API and UI response returned by the Messy CSV Cleaner pipeline."""

    request_id: str = Field(min_length=1, description="Unique identifier for this cleaning run.")
    scenario_id: str | None = Field(
        default=None,
        description="Seed scenario identifier when invoked from a preset.",
    )
    execution_mode: ExecutionMode = Field(description="Engine path used for this run.")
    model_used: str = Field(min_length=1, description="Model ID or 'deterministic-local'.")
    headers: list[str] = Field(min_length=1, description="Ordered CSV headers.")
    cleaned_rows: list[dict[str, str]] = Field(
        default_factory=list,
        description="Cleaned row dictionaries keyed by header.",
    )
    cleaned_csv: str = Field(min_length=1, description="Serialized cleaned CSV output.")
    changes: list[ChangeRecord] = Field(
        default_factory=list,
        description="Chronological audit trail of every modification.",
    )
    warnings: list[AmbiguityWarning] = Field(
        default_factory=list,
        description="Ambiguity warnings requiring user awareness.",
    )
    column_profiles: list[ColumnProfile] = Field(
        default_factory=list,
        description="Detected semantic profiles for all columns.",
    )
    summary: CleaningSummaryMetrics = Field(description="Aggregate run metrics.")
    applied_policy: CleaningPolicy = Field(description="Effective cleaning policy used.")


class SeedScenarioMeta(StrictSchema):
    """Metadata describing a pre-loaded demo dataset in data/seed_data/."""

    scenario_id: str = Field(min_length=1, description="Unique scenario key.")
    title: str = Field(min_length=1, description="Short UI title for preset button.")
    description: str = Field(min_length=1, description="Messiness patterns demonstrated.")
    filename: str = Field(min_length=1, description="Filename inside data/seed_data/.")
    recommended_twist: str | None = Field(
        default=None,
        description="Optional example twist rule tailored to this preset.",
    )


class MockCacheCatalog(StrictSchema):
    """Schema for data/mock_responses.json supporting scenario and hash lookup."""

    version: str = Field(default="1.0.0", description="Mock catalog format version.")
    responses_by_scenario: dict[str, CleanCsvResponse] = Field(
        default_factory=dict,
        description="Cached responses indexed by seed scenario_id.",
    )
    responses_by_hash: dict[str, CleanCsvResponse] = Field(
        default_factory=dict,
        description="Cached responses indexed by SHA-256 of normalized CSV and policy.",
    )


class ExpectedCellAssertion(StrictSchema):
    """Exact cell check evaluated by eval/run_eval.py."""

    row_index: int = Field(ge=0, description="0-based index inside cleaned_rows.")
    column_name: str = Field(min_length=1, description="Column header to check.")
    expected_value: str = Field(description="Expected cleaned cell value.")


class EvalExpectedAssertions(StrictSchema):
    """Deterministic grading rubric for an automated evaluation test case."""

    expected_cleaned_row_count: int | None = Field(default=None, ge=0)
    min_blank_rows_removed: int = Field(default=0, ge=0)
    min_duplicates_removed: int = Field(default=0, ge=0)
    min_ambiguous_dates_resolved: int = Field(default=0, ge=0)
    required_change_types: list[ChangeType] = Field(default_factory=list)
    must_contain_substrings_in_csv: list[str] = Field(default_factory=list)
    must_not_contain_substrings_in_csv: list[str] = Field(default_factory=list)
    expected_cells: list[ExpectedCellAssertion] = Field(default_factory=list)


class EvalTestCase(StrictSchema):
    """Single golden test case in eval/golden_dataset.json."""

    case_id: str = Field(min_length=1, description="Unique test identifier.")
    category: Literal["standard", "edge_case", "adversarial"] = Field(
        description="Evaluation bucket for reporting.",
    )
    description: str = Field(min_length=1, description="What this test verifies.")
    request: CleanCsvRequest = Field(description="Input payload sent to pipeline.")
    assertions: EvalExpectedAssertions = Field(description="Expected outcomes.")


class EvalDatasetFile(StrictSchema):
    """Container model for eval/golden_dataset.json."""

    version: str = Field(default="1.0.0", description="Golden dataset version.")
    cases: list[EvalTestCase] = Field(min_length=1, description="Evaluation cases.")


class EvalCaseResult(StrictSchema):
    """Execution outcome for a single golden test case."""

    case_id: str = Field(min_length=1)
    category: Literal["standard", "edge_case", "adversarial"]
    is_passed: bool = Field(description="True when all assertions succeeded.")
    execution_mode: ExecutionMode
    latency_ms: float = Field(ge=0.0)
    estimated_tokens: int = Field(ge=0)
    failure_reasons: list[str] = Field(default_factory=list)


class EvalSuiteReport(StrictSchema):
    """Aggregate benchmark summary produced by eval/run_eval.py."""

    total_cases: int = Field(ge=0)
    passed_cases: int = Field(ge=0)
    pass_rate_pct: float = Field(ge=0.0, le=100.0)
    p50_latency_ms: float = Field(ge=0.0)
    p95_latency_ms: float = Field(ge=0.0)
    total_estimated_tokens: int = Field(ge=0)
    results: list[EvalCaseResult] = Field(default_factory=list)
```

#### 5. [src/config.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/config.py)
```python
"""Centralized configuration, model IDs, and retrieval/generation constants."""

import os
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field


PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent
PROMPTS_PATH: Path = PROJECT_ROOT / "prompts" / "prompts.yaml"
MOCK_RESPONSES_PATH: Path = PROJECT_ROOT / "data" / "mock_responses.json"
SEED_DATA_DIR: Path = PROJECT_ROOT / "data" / "seed_data"
GOLDEN_DATASET_PATH: Path = PROJECT_ROOT / "eval" / "golden_dataset.json"

PRIMARY_MODEL_ID: str = "gemini-4-hydrogen"
FALLBACK_MODEL_ID: str = "gemini-3.5-flash-lite"
REASONING_MODEL_ID: str = "gemini-4-argon"

DEFAULT_TEMPERATURE: float = 0.0
MAX_OUTPUT_TOKENS: int = 4096
API_TIMEOUT_SECONDS: float = 18.0
MAX_API_RETRIES: int = 2
RETRY_BACKOFF_SECONDS: float = 0.75

MAX_INPUT_CSV_BYTES: int = 2_097_152
MAX_CSV_ROWS: int = 5000

SAMPLE_ROWS_FOR_COLUMN_INFERENCE: int = 25
COLUMN_TYPE_CONFIDENCE_RATIO: float = 0.60
NAME_SIMILARITY_THRESHOLD: float = 0.80
DEDUP_SIMILARITY_THRESHOLD: float = 0.90
PHONETIC_KEY_MAX_LENGTH: int = 8
MAX_CANDIDATE_CLUSTERS_PER_CALL: int = 40
MAX_TWIST_SAMPLE_ROWS: int = 150


def _load_dotenv_file(env_path: Path) -> None:
    """Populate os.environ from .env using python-dotenv or stdlib fallback."""
    if not env_path.exists():
        return
    try:
        from dotenv import load_dotenv

        load_dotenv(dotenv_path=env_path, override=False)
    except ImportError:
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, raw_val = line.split("=", 1)
            key = key.strip()
            val = raw_val.strip().strip("\"'")
            if key and key not in os.environ:
                os.environ[key] = val


def _parse_bool_env(name: str, default: bool) -> bool:
    """Parse common truthy/falsy environment strings cleanly."""
    raw = os.getenv(name)
    if raw is None:
        return default
    normalized = raw.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    return default


class AppConfig(BaseModel):
    """Immutable application settings loaded once at startup."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    project_root: Path = Field(default=PROJECT_ROOT)
    prompts_path: Path = Field(default=PROMPTS_PATH)
    mock_responses_path: Path = Field(default=MOCK_RESPONSES_PATH)
    seed_data_dir: Path = Field(default=SEED_DATA_DIR)
    golden_dataset_path: Path = Field(default=GOLDEN_DATASET_PATH)

    gemini_api_key: str = Field(default="")
    gemini_api_version: str = Field(default="v1")
    use_mock: bool = Field(default=True)

    primary_model_id: str = Field(default=PRIMARY_MODEL_ID)
    fallback_model_id: str = Field(default=FALLBACK_MODEL_ID)
    reasoning_model_id: str = Field(default=REASONING_MODEL_ID)

    default_temperature: float = Field(default=DEFAULT_TEMPERATURE, ge=0.0, le=1.0)
    max_output_tokens: int = Field(default=MAX_OUTPUT_TOKENS, ge=256, le=32768)
    api_timeout_seconds: float = Field(default=API_TIMEOUT_SECONDS, gt=0.0)
    max_api_retries: int = Field(default=MAX_API_RETRIES, ge=0, le=5)
    retry_backoff_seconds: float = Field(default=RETRY_BACKOFF_SECONDS, ge=0.0)

    max_input_csv_bytes: int = Field(default=MAX_INPUT_CSV_BYTES, ge=1024)
    max_csv_rows: int = Field(default=MAX_CSV_ROWS, ge=10)

    sample_rows_for_column_inference: int = Field(
        default=SAMPLE_ROWS_FOR_COLUMN_INFERENCE, ge=5, le=200
    )
    column_type_confidence_ratio: float = Field(
        default=COLUMN_TYPE_CONFIDENCE_RATIO, gt=0.0, le=1.0
    )
    name_similarity_threshold: float = Field(
        default=NAME_SIMILARITY_THRESHOLD, ge=0.5, le=1.0
    )
    dedup_similarity_threshold: float = Field(
        default=DEDUP_SIMILARITY_THRESHOLD, ge=0.5, le=1.0
    )
    phonetic_key_max_length: int = Field(default=PHONETIC_KEY_MAX_LENGTH, ge=4, le=16)
    max_candidate_clusters_per_call: int = Field(
        default=MAX_CANDIDATE_CLUSTERS_PER_CALL, ge=1, le=200
    )
    max_twist_sample_rows: int = Field(default=MAX_TWIST_SAMPLE_ROWS, ge=10, le=1000)

    app_host: str = Field(default="127.0.0.1")
    app_port: int = Field(default=8000, ge=1, le=65535)


def load_settings() -> AppConfig:
    """Load environment overrides and construct frozen AppConfig."""
    _load_dotenv_file(PROJECT_ROOT / ".env")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    default_mock = not bool(api_key)
    use_mock = _parse_bool_env("USE_MOCK", default=default_mock)

    return AppConfig(
        gemini_api_key=api_key,
        gemini_api_version=os.getenv("GEMINI_API_VERSION", "v1").strip() or "v1",
        use_mock=use_mock,
        primary_model_id=os.getenv("PRIMARY_MODEL_ID", PRIMARY_MODEL_ID).strip() or PRIMARY_MODEL_ID,
        fallback_model_id=os.getenv("FALLBACK_MODEL_ID", FALLBACK_MODEL_ID).strip() or FALLBACK_MODEL_ID,
        reasoning_model_id=os.getenv("REASONING_MODEL_ID", REASONING_MODEL_ID).strip() or REASONING_MODEL_ID,
        default_temperature=float(os.getenv("DEFAULT_TEMPERATURE", str(DEFAULT_TEMPERATURE))),
        max_output_tokens=int(os.getenv("MAX_OUTPUT_TOKENS", str(MAX_OUTPUT_TOKENS))),
        api_timeout_seconds=float(os.getenv("API_TIMEOUT_SECONDS", str(API_TIMEOUT_SECONDS))),
        max_api_retries=int(os.getenv("MAX_API_RETRIES", str(MAX_API_RETRIES))),
        app_host=os.getenv("APP_HOST", "127.0.0.1").strip() or "127.0.0.1",
        app_port=int(os.getenv("APP_PORT", "8000")),
    )


def build_generation_config(
    model_id: str,
    max_output_tokens: int | None = None,
) -> dict[str, int | float]:
    """Build Interactions API generation_config respecting Gemini 4 parameter rules."""
    limit = max_output_tokens if max_output_tokens is not None else SETTINGS.max_output_tokens
    config: dict[str, int | float] = {"max_output_tokens": limit}
    if model_id.startswith("gemini-3.5") or model_id.startswith("gemini-3.1"):
        config["temperature"] = SETTINGS.default_temperature
    return config


SETTINGS: AppConfig = load_settings()
GEMINI_API_KEY: str = SETTINGS.gemini_api_key
USE_MOCK: bool = SETTINGS.use_mock
```

---

### Summary & Verification
- **Created:** `docs/PLAN.md`, `docs/ARCHITECTURE.md`, `docs/architecture.mmd`, `src/schemas.py`, `src/config.py`.
- **Verification:** Ran Python validation checking file existence/non-emptiness, zero placeholders (`TODO`, `pass`, `...`), `CleanCsvRequest` validation, `LLMResolutionPlan.model_json_schema()` generation without `additionalProperties`, and `build_generation_config(PRIMARY_MODEL_ID)` — output: `VERDICT: PASS`.

Reply **"next"** to proceed with **Wave 2** (`prompts/prompts.yaml`, `src/pipeline.py`, `data/seed_data/`), or let me know if you want edits to Wave 1 first.

---

## Turn 4 — User  
*2026-12-01T09:19:58Z*

kitne stages hai project mein kon konse stages ho gye hai??

### Assistant

Project build ke total **4 Waves (stages)** hain. Abhi **Wave 1 complete** ho chuka hai, aur **3 Waves baaki** hain:

| Wave | Status | Files / Deliverables |
|---|---|---|
| **Wave 1 — Blueprint & Strict Contracts** | **Done** | [docs/PLAN.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/PLAN.md), [docs/ARCHITECTURE.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/ARCHITECTURE.md), [docs/architecture.mmd](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/architecture.mmd), [src/schemas.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/schemas.py), [src/config.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/config.py) |
| **Wave 2 — Prompts, Core AI Engine & Seed Data** | **Pending (Next)** | `prompts/prompts.yaml`, `src/pipeline.py`, `data/seed_data/` (3–5 sample CSVs) |
| **Wave 3 — App Entrypoint, Mock Cache & Env** | **Pending** | `design-system/MASTER.md`, `src/app.py` (FastAPI + UI), `data/mock_responses.json`, `requirements.txt`, `.env.example`, `.gitignore` |
| **Wave 4 — Automated Evals & Judge Kit** | **Pending** | `eval/golden_dataset.json`, `eval/run_eval.py`, `DEMO_SCRIPT.md`, `README.md` |

*(Note: Agar aap cleaning algorithm ke internal stages puch rahe hain, toh `src/pipeline.py` mein **6 pipeline stages** honge — Ingestion/Blank Rows -> Column Profiling -> Deterministic Normalizers -> Phonetic Blocking -> Gemini 4 Resolution -> Deduplication & Audit — jo **Wave 2** mein implement honge.)*

Jab aap ready hon, bas **"next"** likh dijiye **Wave 2** start karne ke liye.

---

## Turn 5 — User  
*2026-12-01T09:20:34Z*

what about frontend in which step it is made?

### Assistant

The frontend is built in **Wave 3 — App Entrypoint, Mock Cache & Environment** inside `src/app.py` (served directly by FastAPI so a single command launches both the API and UI with no separate frontend build step).

Specifically, in **Wave 3** we will:
1. Run `ui-ux-pro-max` (`--design-system --persist`) to generate `design-system/MASTER.md` (palette, font pairing, layout, and anti-patterns) per [sprint-skill-routing.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.agents/rules/sprint-skill-routing.md).
2. Build the single-screen interactive frontend in `src/app.py` with:
   - CSV file upload, raw CSV paste box, and one-click seed dataset presets
   - Policy controls + live **Judge Twist Rule** input
   - Summary KPIs, **Ambiguity Warning** banner (e.g., `03/04/2026`), cleaned table preview, filterable cell-level **Change Report**, and one-click CSV / Audit JSON download.

Reply **"next"** whenever you're ready to build **Wave 2** (`prompts/prompts.yaml`, `src/pipeline.py`, and `data/seed_data/`), which powers the Wave 3 frontend.

---

## Turn 6 — User  
*2026-12-01T09:21:25Z*

start the wave 2

### Assistant

### Wave 2 Files Created

#### 1. [prompts/prompts.yaml](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/prompts/prompts.yaml)
```yaml
version: "1.0.0"
system_prompt: |
  You are a strict tabular data-hygiene and entity-resolution specialist for student and campus CSV datasets.
  Your job is to return a strictly structured JSON plan conforming to LLMResolutionPlan.

  Rules for Name Cluster Disambiguation:
  1. Only set should_merge=true when variants clearly represent spelling typos, doubled letters (e.g., Raahul vs Rahul, Priyaa vs Priya, Karaan vs Karan), phonetic Indian/English spelling differences (e.g., Iyar vs Iyer, Nayar vs Nair), or standard name abbreviations (e.g., Mohd vs Mohammed) of the SAME person.
  2. NEVER merge genuinely distinct people whose names happen to look similar (e.g., Aman Gupta vs Amit Gupta, Rohan Patel vs Sohan Patel, Neha Singh vs Nisha Singh). Set should_merge=false for distinct names.
  3. Prefer the most natural full canonical spelling (expand Mohd -> Mohammed, prefer Rahul over Raahul, prefer higher-frequency clean spellings).
  4. Every raw_variant in mappings must exactly match one of the provided variants in that cluster.

  Rules for Custom Twist Instructions:
  1. When custom_twist_instruction is non-empty, inspect the provided sample rows and emit twist_patches ONLY for existing source_row_number and column_name values (or column_name="__ROW__" with drop_row=true).
  2. Never invent row numbers, column names, or fabricated student data.
  3. Keep reason concise and auditable for the cell-level change report.
task_template: |
  Analyze the following candidate name clusters and optional live sprint twist instruction.
  Return a valid JSON object matching LLMResolutionPlan.

  CSV Headers:
  {headers_json}

  Column Profiles:
  {column_profiles_json}

  Effective Cleaning Policy:
  {policy_json}

  Candidate Name Clusters:
  {name_clusters_json}

  Custom Twist Instruction:
  {custom_twist_instruction}

  Indexed Sample Rows (1-based source_row_number):
  {sample_rows_json}

  Reference Few-Shot Examples:
  {few_shot_block}
few_shot_examples:
  - title: "Spelling typo and abbreviation canonicalization"
    input_summary: |
      Clusters:
      - cl_001 (column: Student Name): variants=[{"variant": "Raahul Sharma", "count": 1}, {"variant": "Rahul Sharma", "count": 2}]
      - cl_002 (column: Student Name): variants=[{"variant": "Mohd Aman", "count": 1}, {"variant": "Mohammed Aman", "count": 1}]
      Custom Twist: None
    expected_json: |
      {
        "name_resolutions": [
          {
            "cluster_id": "cl_001",
            "should_merge": true,
            "canonical_name": "Rahul Sharma",
            "mappings": [
              {"raw_variant": "Raahul Sharma", "canonical_name": "Rahul Sharma"},
              {"raw_variant": "Rahul Sharma", "canonical_name": "Rahul Sharma"}
            ],
            "confidence": "HIGH",
            "rationale": "Doubled vowel typo Raahul consolidated to Rahul Sharma."
          },
          {
            "cluster_id": "cl_002",
            "should_merge": true,
            "canonical_name": "Mohammed Aman",
            "mappings": [
              {"raw_variant": "Mohd Aman", "canonical_name": "Mohammed Aman"},
              {"raw_variant": "Mohammed Aman", "canonical_name": "Mohammed Aman"}
            ],
            "confidence": "HIGH",
            "rationale": "Standard abbreviation Mohd expanded to Mohammed Aman."
          }
        ],
        "twist_patches": [],
        "global_notes": "Merged 2 confirmed spelling/abbreviation clusters."
      }
  - title: "Distinct person guardrail"
    input_summary: |
      Clusters:
      - cl_003 (column: Student Name): variants=[{"variant": "Aman Gupta", "count": 1}, {"variant": "Amit Gupta", "count": 1}]
      Custom Twist: None
    expected_json: |
      {
        "name_resolutions": [
          {
            "cluster_id": "cl_003",
            "should_merge": false,
            "canonical_name": "Aman Gupta",
            "mappings": [],
            "confidence": "HIGH",
            "rationale": "Aman and Amit are distinct given names; do not merge."
          }
        ],
        "twist_patches": [],
        "global_notes": "Preserved distinct student names Aman Gupta and Amit Gupta."
      }
  - title: "Live competition twist patching"
    input_summary: |
      Clusters: []
      Custom Twist: "Normalize Branch abbreviations CSE/CS/CompSci to Computer Science and drop rows where Student Name is Test Entry."
      Rows:
      - row 4: {"Student Name": "Priya Verma", "Branch": "CompSci"}
      - row 7: {"Student Name": "Test Entry", "Branch": "CSE"}
    expected_json: |
      {
        "name_resolutions": [],
        "twist_patches": [
          {
            "source_row_number": 4,
            "column_name": "Branch",
            "new_value": "Computer Science",
            "drop_row": false,
            "reason": "Twist rule normalized CompSci to Computer Science."
          },
          {
            "source_row_number": 7,
            "column_name": "__ROW__",
            "new_value": "[REMOVED]",
            "drop_row": true,
            "reason": "Twist rule dropped placeholder Test Entry row."
          }
        ],
        "global_notes": "Applied Branch normalization and removed Test Entry row."
      }
```

#### 2. [src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py)
```python
"""Hybrid deterministic + Gemini 4 CSV cleaning and audit pipeline."""

from __future__ import annotations

import asyncio
import csv
import hashlib
import io
import json
import re
import time
import uuid
from collections import Counter
from datetime import date, datetime
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import yaml

from src.config import SETTINGS, build_generation_config
from src.schemas import (
    AmbiguityWarning,
    ChangeRecord,
    ChangeType,
    CleanCsvRequest,
    CleanCsvResponse,
    CleaningPolicy,
    CleaningSummaryMetrics,
    ColumnProfile,
    ColumnSemanticType,
    ConfidenceLevel,
    DateOrderPreference,
    DedupStrategy,
    ExecutionMode,
    IndexedRow,
    LLMResolutionPlan,
    MockCacheCatalog,
    NameCaseStyle,
    NameClusterCandidate,
    NameClusterResolution,
    PhoneOutputFormat,
    SeedScenarioMeta,
    TwistCellPatch,
    VariantCountItem,
)

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")
NUMERIC_DATE_REGEX = re.compile(r"^(\d{1,4})[\/\-.](\d{1,2})[\/\-.](\d{1,4})$")
ORDINAL_SUFFIX_REGEX = re.compile(r"(\d{1,2})(st|nd|rd|th)\b", re.IGNORECASE)
PHONE_HINT_CHARS_REGEX = re.compile(r"^[\d\s+\-().]+$")
NUMERIC_VALUE_REGEX = re.compile(r"^[+-]?\d+(?:\.\d+)?$")

NAMED_DATE_FORMATS = (
    "%d %b %Y",
    "%d %B %Y",
    "%b %d, %Y",
    "%B %d, %Y",
    "%b %d %Y",
    "%B %d %Y",
    "%d-%b-%Y",
    "%d-%B-%Y",
    "%Y %b %d",
    "%Y %B %d",
    "%d %b %y",
    "%d %B %y",
    "%b %d, %y",
    "%B %d, %y",
)

EMAIL_HEADER_HINTS = ("email", "e-mail", "mail")
PHONE_HEADER_HINTS = ("phone", "mobile", "contact", "whatsapp", "tel", "cell", "ph_no", "phno")
DATE_HEADER_HINTS = ("date", "dob", "birth", "applied", "joined", "session", "created", "submitted")
ID_HEADER_HINTS = ("roll", "reg_no", "registration_no", "student_id", "emp_id", "id", "code", "room")
NON_PERSON_NAME_HINTS = (
    "team",
    "club",
    "branch",
    "dept",
    "department",
    "hostel",
    "company",
    "college",
    "school",
    "track",
    "course",
    "status",
    "email",
    "room",
)
PERSON_NAME_HEADER_HINTS = (
    "name",
    "student",
    "participant",
    "candidate",
    "resident",
    "member",
    "attendee",
    "learner",
    "applicant",
    "person",
)

NAME_ABBREVIATION_MAP = {
    "mohd": "mohammed",
    "md": "mohammed",
    "mohd.": "mohammed",
    "md.": "mohammed",
    "km": "kumari",
}

ACADEMIC_TRACK_ALIASES = {
    "cs": "Computer Science",
    "cse": "Computer Science",
    "compsci": "Computer Science",
    "comp sci": "Computer Science",
    "computer sci": "Computer Science",
    "ece": "Electronics",
    "eee": "Electrical & Electronics",
    "it": "Information Technology",
    "info tech": "Information Technology",
    "mech": "Mechanical Engineering",
    "me": "Mechanical Engineering",
    "ce": "Civil Engineering",
    "ai": "Artificial Intelligence",
    "aiml": "Artificial Intelligence & ML",
}


class _AuditCollector:
    """Tracks cell-level ChangeRecords, AmbiguityWarnings, and summary counts."""

    def __init__(self) -> None:
        self.changes: list[ChangeRecord] = []
        self.warnings: list[AmbiguityWarning] = []
        self.invalid_phone_rows: set[int] = set()
        self.blank_rows_removed: int = 0
        self.duplicate_rows_removed: int = 0
        self.dates_normalized: int = 0
        self.ambiguous_dates_resolved: int = 0
        self.phones_normalized: int = 0
        self.names_canonicalized: int = 0
        self.twist_actions_applied: int = 0
        self.invalid_values_flagged: int = 0

    def add_change(
        self,
        source_row_number: int,
        column_name: str,
        change_type: ChangeType,
        before_value: str,
        after_value: str,
        reason: str,
        confidence: ConfidenceLevel = ConfidenceLevel.HIGH,
        matched_source_row: int | None = None,
    ) -> None:
        change_id = f"CHG-{len(self.changes) + 1:04d}"
        self.changes.append(
            ChangeRecord(
                change_id=change_id,
                source_row_number=source_row_number,
                column_name=column_name,
                change_type=change_type,
                before_value=before_value,
                after_value=after_value,
                reason=reason,
                confidence=confidence,
                matched_source_row=matched_source_row,
            )
        )
        if change_type == ChangeType.BLANK_ROW_REMOVED:
            self.blank_rows_removed += 1
        elif change_type == ChangeType.DUPLICATE_ROW_REMOVED:
            self.duplicate_rows_removed += 1
        elif change_type == ChangeType.DATE_NORMALIZED:
            self.dates_normalized += 1
        elif change_type == ChangeType.AMBIGUOUS_DATE_RESOLVED:
            self.dates_normalized += 1
            self.ambiguous_dates_resolved += 1
        elif change_type == ChangeType.PHONE_NORMALIZED:
            self.phones_normalized += 1
        elif change_type in {
            ChangeType.NAME_CASE_WHITESPACE_FIXED,
            ChangeType.NAME_SPELLING_CANONICALIZED,
        }:
            self.names_canonicalized += 1
        elif change_type == ChangeType.TWIST_RULE_APPLIED:
            self.twist_actions_applied += 1
        elif change_type == ChangeType.INVALID_VALUE_FLAGGED:
            self.invalid_values_flagged += 1


def load_prompts(path: Path | None = None) -> dict[str, Any]:
    """Load and validate versioned prompt templates from prompts/prompts.yaml."""
    target = path or SETTINGS.prompts_path
    if not target.exists():
        raise FileNotFoundError(f"Prompts file not found: {target}")
    data = yaml.safe_load(target.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("prompts.yaml must deserialize to a mapping")
    required_keys = {"version", "system_prompt", "task_template", "few_shot_examples"}
    missing = required_keys - set(data.keys())
    if missing:
        raise ValueError(f"prompts.yaml missing required keys: {sorted(missing)}")
    return data


def list_seed_scenarios() -> list[SeedScenarioMeta]:
    """Return validated metadata for all seed scenarios in data/seed_data/."""
    catalog_path = SETTINGS.seed_data_dir / "catalog.json"
    if not catalog_path.exists():
        return []
    raw_items = json.loads(catalog_path.read_text(encoding="utf-8"))
    return [SeedScenarioMeta.model_validate(item) for item in raw_items]


def load_seed_csv(scenario_id: str) -> str:
    """Load raw CSV text for a registered seed scenario_id."""
    scenarios = {item.scenario_id: item for item in list_seed_scenarios()}
    if scenario_id not in scenarios:
        raise KeyError(f"Unknown seed scenario_id: {scenario_id}")
    csv_path = SETTINGS.seed_data_dir / scenarios[scenario_id].filename
    if not csv_path.exists():
        raise FileNotFoundError(f"Seed CSV missing on disk: {csv_path}")
    return csv_path.read_text(encoding="utf-8")


def compute_request_hash(raw_csv: str, policy: CleaningPolicy) -> str:
    """Compute stable SHA-256 cache key from normalized CSV newlines and policy."""
    normalized_csv = raw_csv.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n").strip()
    payload = f"{normalized_csv}\n--POLICY--\n{policy.model_dump_json()}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _lookup_mock_cache(request: CleanCsvRequest, start_perf: float) -> CleanCsvResponse | None:
    """Return precomputed CleanCsvResponse from mock_responses.json if matched."""
    if not SETTINGS.mock_responses_path.exists():
        return None
    try:
        catalog = MockCacheCatalog.model_validate_json(
            SETTINGS.mock_responses_path.read_text(encoding="utf-8")
        )
    except (OSError, ValueError):
        return None

    req_hash = compute_request_hash(request.raw_csv, request.policy)
    cached: CleanCsvResponse | None = catalog.responses_by_hash.get(req_hash)
    if cached is None and request.scenario_id and request.policy == CleaningPolicy():
        cached = catalog.responses_by_scenario.get(request.scenario_id)
    if cached is None:
        return None

    elapsed_ms = round((time.perf_counter() - start_perf) * 1000.0, 2)
    updated_summary = cached.summary.model_copy(update={"latency_ms": elapsed_ms})
    return cached.model_copy(
        update={
            "request_id": f"req_{uuid.uuid4().hex[:12]}",
            "execution_mode": ExecutionMode.MOCK_CACHE,
            "summary": updated_summary,
        }
    )


def _sniff_delimiter(header_line: str) -> str:
    """Detect common CSV delimiter from the header line."""
    candidates = (",", ";", "\t", "|")
    counts = {sep: header_line.count(sep) for sep in candidates}
    best_sep = max(candidates, key=lambda sep: counts[sep])
    return best_sep if counts[best_sep] > 0 else ","


def _deduplicate_headers(raw_headers: list[str]) -> list[str]:
    """Ensure every header is non-empty and unique while preserving order."""
    seen: dict[str, int] = {}
    cleaned: list[str] = []
    for idx, raw in enumerate(raw_headers, start=1):
        base = re.sub(r"\s+", " ", raw.strip()) or f"Column_{idx}"
        count = seen.get(base, 0) + 1
        seen[base] = count
        cleaned.append(base if count == 1 else f"{base}_{count}")
    return cleaned


def _ingest_csv(
    raw_csv: str,
    policy: CleaningPolicy,
    audit: _AuditCollector,
) -> tuple[list[str], list[IndexedRow], int]:
    """Parse CSV text, align ragged rows, index 1-based rows, and drop blank lines."""
    raw_bytes = raw_csv.encode("utf-8")
    if len(raw_bytes) > SETTINGS.max_input_csv_bytes:
        raise ValueError(
            f"CSV exceeds maximum size of {SETTINGS.max_input_csv_bytes} bytes"
        )

    text = raw_csv.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    non_empty_lines = [line for line in text.split("\n") if line.strip()]
    if not non_empty_lines:
        raise ValueError("CSV contains no header or data rows")

    delimiter = _sniff_delimiter(non_empty_lines[0])
    parsed_rows = list(csv.reader(io.StringIO(text), delimiter=delimiter))
    if not parsed_rows or all(cell.strip() == "" for cell in parsed_rows[0]):
        raise ValueError("CSV header row is missing or empty")

    headers = _deduplicate_headers(parsed_rows[0])
    data_rows = parsed_rows[1:]
    if len(data_rows) > SETTINGS.max_csv_rows:
        raise ValueError(f"CSV exceeds maximum row limit of {SETTINGS.max_csv_rows}")

    indexed_rows: list[IndexedRow] = []
    for source_row_num, raw_row in enumerate(data_rows, start=2):
        if all(cell.strip() == "" for cell in raw_row):
            if policy.drop_blank_rows:
                audit.add_change(
                    source_row_number=source_row_num,
                    column_name="__ROW__",
                    change_type=ChangeType.BLANK_ROW_REMOVED,
                    before_value=delimiter.join(raw_row),
                    after_value="[REMOVED]",
                    reason="Removed completely blank or delimiter-only row.",
                )
                continue
        aligned = list(raw_row)
        if len(aligned) < len(headers):
            aligned.extend([""] * (len(headers) - len(aligned)))
        elif len(aligned) > len(headers):
            trailing = aligned[len(headers):]
            aligned = aligned[: len(headers)]
            non_empty_trailing = [item.strip() for item in trailing if item.strip()]
            if non_empty_trailing:
                tail = " ".join(non_empty_trailing)
                aligned[-1] = f"{aligned[-1]} {tail}".strip()
        row_dict = {header: value for header, value in zip(headers, aligned)}
        indexed_rows.append(IndexedRow(source_row_number=source_row_num, values=row_dict))

    return headers, indexed_rows, len(data_rows)


def _looks_like_phone(value: str) -> bool:
    stripped = value.strip()
    if not stripped or not PHONE_HINT_CHARS_REGEX.match(stripped):
        return False
    digits = re.sub(r"\D", "", stripped)
    if len(digits) == 10 and digits[0] in "6789":
        return True
    if len(digits) == 11 and digits.startswith("0") and digits[1] in "6789":
        return True
    if len(digits) == 12 and digits.startswith("91") and digits[2] in "6789":
        return True
    if stripped.startswith("+") and 10 <= len(digits) <= 15:
        return True
    return False


def _looks_like_date(value: str) -> bool:
    stripped = value.strip()
    if not stripped:
        return False
    if NUMERIC_DATE_REGEX.match(stripped):
        return True
    cleaned = ORDINAL_SUFFIX_REGEX.sub(r"\1", stripped)
    for fmt in NAMED_DATE_FORMATS:
        try:
            datetime.strptime(cleaned, fmt)
            return True
        except ValueError:
            continue
    return False


def _infer_date_order_for_column(
    rows: list[IndexedRow],
    column_name: str,
    policy: CleaningPolicy,
) -> str:
    """Infer DMY vs MDY vs YMD across all numeric dates in a DATE column."""
    if policy.date_order in {
        DateOrderPreference.DMY,
        DateOrderPreference.MDY,
        DateOrderPreference.YMD,
    }:
        return policy.date_order.value

    dmy_votes = 0
    mdy_votes = 0
    ymd_votes = 0
    for row in rows:
        raw = row.values.get(column_name, "").strip()
        match = NUMERIC_DATE_REGEX.match(raw)
        if not match:
            continue
        p1, p2, p3 = int(match.group(1)), int(match.group(2)), int(match.group(3))
        if len(match.group(1)) == 4 and 1 <= p2 <= 12 and 1 <= p3 <= 31:
            ymd_votes += 1
        elif p1 > 12 and 1 <= p2 <= 12:
            dmy_votes += 1
        elif p2 > 12 and 1 <= p1 <= 12:
            mdy_votes += 1

    if dmy_votes > mdy_votes:
        return "DMY"
    if mdy_votes > dmy_votes:
        return "MDY"
    if ymd_votes > 0 and dmy_votes == 0 and mdy_votes == 0:
        return "YMD"
    return policy.ambiguous_date_tie_breaker


def _classify_column(
    header: str,
    values: list[str],
    all_rows: list[IndexedRow],
    policy: CleaningPolicy,
) -> ColumnProfile:
    """Dynamically infer semantic type for an arbitrary unseen CSV column."""
    h_lower = header.strip().lower()
    non_empty = [val.strip() for val in values if val.strip()]
    samples = non_empty[: SETTINGS.sample_rows_for_column_inference]
    total = max(len(samples), 1)

    email_ratio = sum(1 for v in samples if EMAIL_REGEX.match(v)) / total
    phone_ratio = sum(1 for v in samples if _looks_like_phone(v)) / total
    date_ratio = sum(1 for v in samples if _looks_like_date(v)) / total
    numeric_ratio = sum(1 for v in samples if NUMERIC_VALUE_REGEX.match(v)) / total

    has_email_hint = any(tok in h_lower for tok in EMAIL_HEADER_HINTS)
    has_phone_hint = any(tok in h_lower for tok in PHONE_HEADER_HINTS)
    has_date_hint = any(tok in h_lower for tok in DATE_HEADER_HINTS)
    has_id_hint = any(tok == h_lower or tok in h_lower.split("_") or tok in h_lower for tok in ID_HEADER_HINTS)
    has_non_person_hint = any(tok in h_lower for tok in NON_PERSON_NAME_HINTS)
    has_person_hint = (not has_non_person_hint) and any(
        tok in h_lower for tok in PERSON_NAME_HEADER_HINTS
    )

    semantic_type = ColumnSemanticType.FREE_TEXT
    if has_email_hint or email_ratio >= SETTINGS.column_type_confidence_ratio:
        semantic_type = ColumnSemanticType.EMAIL
    elif has_phone_hint or phone_ratio >= SETTINGS.column_type_confidence_ratio:
        semantic_type = ColumnSemanticType.PHONE
    elif has_date_hint or date_ratio >= SETTINGS.column_type_confidence_ratio:
        semantic_type = ColumnSemanticType.DATE
    elif has_person_hint:
        semantic_type = ColumnSemanticType.PERSON_NAME
    elif has_id_hint:
        semantic_type = ColumnSemanticType.IDENTIFIER
    elif non_empty and numeric_ratio >= SETTINGS.column_type_confidence_ratio:
        semantic_type = ColumnSemanticType.NUMERIC
    elif non_empty:
        unique_ratio = len({v.lower() for v in non_empty}) / len(non_empty)
        avg_words = sum(len(v.split()) for v in non_empty) / len(non_empty)
        if unique_ratio <= 0.65 and avg_words <= 3.0:
            semantic_type = ColumnSemanticType.CATEGORY
        elif avg_words <= 3.0 and all(
            re.match(r"^[A-Za-z][A-Za-z .'\-]+$", v) for v in samples
        ):
            semantic_type = ColumnSemanticType.PERSON_NAME

    inferred_order: str | None = None
    if semantic_type == ColumnSemanticType.DATE:
        inferred_order = _infer_date_order_for_column(all_rows, header, policy)

    return ColumnProfile(
        column_name=header,
        semantic_type=semantic_type,
        inferred_date_order=inferred_order,
        non_empty_count=len(non_empty),
        sample_values=samples[:5],
    )


def _profile_columns(
    headers: list[str],
    rows: list[IndexedRow],
    policy: CleaningPolicy,
) -> list[ColumnProfile]:
    """Profile all CSV columns dynamically without hardcoding column names."""
    profiles: list[ColumnProfile] = []
    for header in headers:
        col_values = [row.values.get(header, "") for row in rows]
        profiles.append(_classify_column(header, col_values, rows, policy))
    return profiles


def _expand_two_digit_year(year_raw: str) -> int:
    year = int(year_raw)
    if len(year_raw) == 2:
        return 2000 + year if year <= 49 else 1900 + year
    return year


def _safe_build_date(year: int, month: int, day: int) -> date | None:
    try:
        return date(year, month, day)
    except ValueError:
        return None


def _normalize_date_cell(
    raw_value: str,
    profile: ColumnProfile,
    policy: CleaningPolicy,
    source_row_number: int,
    audit: _AuditCollector,
) -> str:
    """Normalize mixed and ambiguous dates while emitting warnings on dual-valid dates."""
    stripped = raw_value.strip()
    if not stripped:
        return ""

    match = NUMERIC_DATE_REGEX.match(stripped)
    if match:
        g1, g2, g3 = match.group(1), match.group(2), match.group(3)
        p1, p2, p3 = int(g1), int(g2), int(g3)

        if len(g1) == 4:
            parsed = _safe_build_date(p1, p2, p3)
            if parsed is None:
                audit.add_change(
                    source_row_number=source_row_number,
                    column_name=profile.column_name,
                    change_type=ChangeType.INVALID_VALUE_FLAGGED,
                    before_value=raw_value,
                    after_value=stripped,
                    reason="Invalid calendar date preserved without destructive overwrite.",
                    confidence=ConfidenceLevel.LOW,
                )
                return stripped
            formatted = parsed.strftime(policy.target_date_format)
            if formatted != raw_value:
                audit.add_change(
                    source_row_number=source_row_number,
                    column_name=profile.column_name,
                    change_type=ChangeType.DATE_NORMALIZED,
                    before_value=raw_value,
                    after_value=formatted,
                    reason="Normalized ISO/YMD date format.",
                )
            return formatted

        year = _expand_two_digit_year(g3)
        if 1 <= p1 <= 12 and 1 <= p2 <= 12 and p1 != p2:
            dmy_date = _safe_build_date(year, p2, p1)
            mdy_date = _safe_build_date(year, p1, p2)
            active_order = (
                policy.date_order.value
                if policy.date_order in {DateOrderPreference.DMY, DateOrderPreference.MDY}
                else (
                    profile.inferred_date_order
                    if profile.inferred_date_order in {"DMY", "MDY"}
                    else policy.ambiguous_date_tie_breaker
                )
            )
            chosen_date = dmy_date if active_order == "DMY" else mdy_date
            alt_date = mdy_date if active_order == "DMY" else dmy_date
            if chosen_date is not None and alt_date is not None:
                chosen_str = chosen_date.strftime(policy.target_date_format)
                alt_str = alt_date.strftime(policy.target_date_format)
                basis = (
                    f"Explicit policy {active_order}"
                    if policy.date_order in {DateOrderPreference.DMY, DateOrderPreference.MDY}
                    else f"Inferred column order {active_order} (tie-breaker {policy.ambiguous_date_tie_breaker})"
                )
                audit.warnings.append(
                    AmbiguityWarning(
                        source_row_number=source_row_number,
                        column_name=profile.column_name,
                        raw_value=raw_value,
                        resolved_value=chosen_str,
                        alternative_interpretations=[alt_str],
                        resolution_basis=basis,
                    )
                )
                audit.add_change(
                    source_row_number=source_row_number,
                    column_name=profile.column_name,
                    change_type=ChangeType.AMBIGUOUS_DATE_RESOLVED,
                    before_value=raw_value,
                    after_value=chosen_str,
                    reason=f"Ambiguous date resolved via {basis}; alternative {alt_str}.",
                    confidence=ConfidenceLevel.MEDIUM,
                )
                return chosen_str

        parsed_dmy = _safe_build_date(year, p2, p1)
        parsed_mdy = _safe_build_date(year, p1, p2)
        preferred = parsed_mdy if profile.inferred_date_order == "MDY" else parsed_dmy
        resolved = preferred if preferred is not None else (parsed_dmy or parsed_mdy)
        if resolved is None:
            audit.add_change(
                source_row_number=source_row_number,
                column_name=profile.column_name,
                change_type=ChangeType.INVALID_VALUE_FLAGGED,
                before_value=raw_value,
                after_value=stripped,
                reason="Impossible calendar date preserved and flagged.",
                confidence=ConfidenceLevel.LOW,
            )
            return stripped

        formatted = resolved.strftime(policy.target_date_format)
        if formatted != raw_value:
            audit.add_change(
                source_row_number=source_row_number,
                column_name=profile.column_name,
                change_type=ChangeType.DATE_NORMALIZED,
                before_value=raw_value,
                after_value=formatted,
                reason="Normalized numeric date into canonical format.",
            )
        return formatted

    cleaned_named = ORDINAL_SUFFIX_REGEX.sub(r"\1", re.sub(r"\s+", " ", stripped))
    for fmt in NAMED_DATE_FORMATS:
        try:
            parsed_named = datetime.strptime(cleaned_named, fmt).date()
            formatted = parsed_named.strftime(policy.target_date_format)
            if formatted != raw_value:
                audit.add_change(
                    source_row_number=source_row_number,
                    column_name=profile.column_name,
                    change_type=ChangeType.DATE_NORMALIZED,
                    before_value=raw_value,
                    after_value=formatted,
                    reason="Normalized named-month date into canonical format.",
                )
            return formatted
        except ValueError:
            continue

    audit.add_change(
        source_row_number=source_row_number,
        column_name=profile.column_name,
        change_type=ChangeType.INVALID_VALUE_FLAGGED,
        before_value=raw_value,
        after_value=stripped,
        reason="Unrecognized date string preserved and flagged.",
        confidence=ConfidenceLevel.LOW,
    )
    return stripped


def _format_phone(country_code: str, national_digits: str, fmt: PhoneOutputFormat) -> str:
    if fmt == PhoneOutputFormat.E164_HYPHEN:
        return f"{country_code}-{national_digits}"
    if fmt == PhoneOutputFormat.E164:
        return f"{country_code}{national_digits}"
    return national_digits


def _normalize_phone_cell(
    raw_value: str,
    column_name: str,
    policy: CleaningPolicy,
    source_row_number: int,
    audit: _AuditCollector,
) -> str:
    """Normalize +91, 0-prefixed, bare 10-digit, and valid international phone numbers."""
    stripped = raw_value.strip()
    if not stripped:
        return ""

    if not PHONE_HINT_CHARS_REGEX.match(stripped):
        audit.invalid_phone_rows.add(source_row_number)
        audit.add_change(
            source_row_number=source_row_number,
            column_name=column_name,
            change_type=ChangeType.INVALID_VALUE_FLAGGED,
            before_value=raw_value,
            after_value=stripped,
            reason="Non-phone characters detected; value preserved and flagged.",
            confidence=ConfidenceLevel.LOW,
        )
        return stripped

    digits = re.sub(r"\D", "", stripped)
    default_cc_digits = policy.default_country_code.lstrip("+")

    if stripped.startswith("00"):
        digits = digits[2:]
        stripped_plus = True
    else:
        stripped_plus = stripped.startswith("+")

    formatted: str | None = None
    if len(digits) == 10 and (digits[0] in "6789" or default_cc_digits != "91"):
        formatted = _format_phone(policy.default_country_code, digits, policy.phone_format)
    elif len(digits) == 11 and digits.startswith("0") and digits[1] in "6789":
        formatted = _format_phone(policy.default_country_code, digits[1:], policy.phone_format)
    elif len(digits) == 12 and digits.startswith(default_cc_digits):
        national = digits[len(default_cc_digits):]
        if len(national) == 10 and (national[0] in "6789" or default_cc_digits != "91"):
            formatted = _format_phone(policy.default_country_code, national, policy.phone_format)
    elif stripped_plus and 10 <= len(digits) <= 15:
        cc = digits[:1] if digits.startswith("1") and len(digits) == 11 else digits[:-10]
        local = digits[len(cc):]
        if cc and len(local) >= 7:
            formatted = _format_phone(f"+{cc}", local, policy.phone_format)
        else:
            formatted = f"+{digits}"

    if formatted is None:
        audit.invalid_phone_rows.add(source_row_number)
        audit.add_change(
            source_row_number=source_row_number,
            column_name=column_name,
            change_type=ChangeType.INVALID_VALUE_FLAGGED,
            before_value=raw_value,
            after_value=stripped,
            reason=f"Invalid phone digit count ({len(digits)} digits); preserved and flagged.",
            confidence=ConfidenceLevel.LOW,
        )
        return stripped

    if formatted != raw_value:
        audit.add_change(
            source_row_number=source_row_number,
            column_name=column_name,
            change_type=ChangeType.PHONE_NORMALIZED,
            before_value=raw_value,
            after_value=formatted,
            reason=f"Normalized phone number to {policy.phone_format.value}.",
        )
    return formatted


def _format_name_case(value: str, case_style: NameCaseStyle) -> str:
    collapsed = re.sub(r"\s+", " ", value.strip())
    if not collapsed:
        return ""
    if case_style == NameCaseStyle.UPPER:
        return collapsed.upper()
    if case_style == NameCaseStyle.LOWER:
        return collapsed.lower()
    return " ".join(part.capitalize() for part in collapsed.split(" "))


def _normalize_cells(
    rows: list[IndexedRow],
    profiles: list[ColumnProfile],
    policy: CleaningPolicy,
    audit: _AuditCollector,
) -> list[IndexedRow]:
    """Apply Stage 3 deterministic normalizers across every profiled column."""
    profile_map = {p.column_name: p for p in profiles}
    normalized_rows: list[IndexedRow] = []

    for row in rows:
        new_values: dict[str, str] = {}
        for col_name, raw_val in row.values.items():
            profile = profile_map[col_name]
            sem = profile.semantic_type
            if sem == ColumnSemanticType.DATE:
                new_values[col_name] = _normalize_date_cell(
                    raw_val, profile, policy, row.source_row_number, audit
                )
            elif sem == ColumnSemanticType.PHONE:
                new_values[col_name] = _normalize_phone_cell(
                    raw_val, col_name, policy, row.source_row_number, audit
                )
            elif sem == ColumnSemanticType.EMAIL:
                cleaned_email = re.sub(r"\s+", "", raw_val.strip()).lower()
                if cleaned_email and not EMAIL_REGEX.match(cleaned_email):
                    audit.add_change(
                        source_row_number=row.source_row_number,
                        column_name=col_name,
                        change_type=ChangeType.INVALID_VALUE_FLAGGED,
                        before_value=raw_val,
                        after_value=cleaned_email,
                        reason="Malformed email address preserved and flagged.",
                        confidence=ConfidenceLevel.LOW,
                    )
                elif cleaned_email != raw_val:
                    audit.add_change(
                        source_row_number=row.source_row_number,
                        column_name=col_name,
                        change_type=ChangeType.EMAIL_NORMALIZED,
                        before_value=raw_val,
                        after_value=cleaned_email,
                        reason="Lowercased and trimmed email address.",
                    )
                new_values[col_name] = cleaned_email
            elif sem == ColumnSemanticType.PERSON_NAME:
                cleaned_name = _format_name_case(raw_val, policy.name_case)
                if cleaned_name != raw_val:
                    audit.add_change(
                        source_row_number=row.source_row_number,
                        column_name=col_name,
                        change_type=ChangeType.NAME_CASE_WHITESPACE_FIXED,
                        before_value=raw_val,
                        after_value=cleaned_name,
                        reason=f"Collapsed spacing and applied {policy.name_case.value} case.",
                    )
                new_values[col_name] = cleaned_name
            else:
                cleaned_text = re.sub(r"\s+", " ", raw_val.strip())
                if cleaned_text != raw_val:
                    audit.add_change(
                        source_row_number=row.source_row_number,
                        column_name=col_name,
                        change_type=ChangeType.WHITESPACE_TRIMMED,
                        before_value=raw_val,
                        after_value=cleaned_text,
                        reason="Trimmed surrounding and repeated whitespace.",
                    )
                new_values[col_name] = cleaned_text
        normalized_rows.append(
            IndexedRow(source_row_number=row.source_row_number, values=new_values)
        )
    return normalized_rows


def _phonetic_token(token: str) -> str:
    low = NAME_ABBREVIATION_MAP.get(token.lower(), token.lower())
    low = low.replace("ph", "f").replace("bh", "b").replace("dh", "d").replace("kh", "k")
    low = low.replace("sh", "s").replace("th", "t").replace("v", "w").replace("z", "s")
    low = low.replace("y", "i")
    low = re.sub(r"([a-z])\1+", r"\1", low)
    return low[: SETTINGS.phonetic_key_max_length]


def _consonant_skeleton(token: str) -> str:
    expanded = NAME_ABBREVIATION_MAP.get(token.lower(), token.lower())
    consonants = re.sub(r"[aeiouy]", "", expanded)
    return re.sub(r"([a-z])\1+", r"\1", consonants)


def _name_phonetic_key(name: str) -> str:
    tokens = [_phonetic_token(tok) for tok in name.split() if tok]
    return " ".join(tokens)


def _are_names_cluster_compatible(name_a: str, name_b: str) -> bool:
    """Guardrail-aware similarity test preventing Aman/Amit or Rohan/Sohan merges."""
    tokens_a = [t.lower() for t in name_a.split() if t]
    tokens_b = [t.lower() for t in name_b.split() if t]
    if not tokens_a or len(tokens_a) != len(tokens_b):
        return False
    if tokens_a[0][0] != tokens_b[0][0]:
        return False

    phon_a = " ".join(_phonetic_token(t) for t in tokens_a)
    phon_b = " ".join(_phonetic_token(t) for t in tokens_b)
    if phon_a == phon_b:
        return True

    full_ratio = SequenceMatcher(None, name_a.lower(), name_b.lower()).ratio()
    if full_ratio < SETTINGS.name_similarity_threshold:
        return False

    for ta, tb in zip(tokens_a, tokens_b):
        pa, pb = _phonetic_token(ta), _phonetic_token(tb)
        if pa == pb:
            continue
        if max(len(ta), len(tb)) <= 5 and _consonant_skeleton(ta) != _consonant_skeleton(tb):
            return False
        if SequenceMatcher(None, ta, tb).ratio() < 0.72:
            return False
    return True


def _pick_suggested_canonical(counts: Counter[str]) -> str:
    """Select clean canonical spelling from variants using expansion and frequency."""
    def score(item: tuple[str, int]) -> tuple[int, int, int, str]:
        variant, freq = item
        tokens = variant.lower().split()
        has_abbrev = int(any(tok in NAME_ABBREVIATION_MAP for tok in tokens))
        doubled_vowel_penalty = len(re.findall(r"(aa|ee|ii|oo|uu)", variant.lower()))
        return (has_abbrev, -freq, doubled_vowel_penalty, variant)

    best_variant = min(counts.items(), key=score)[0]
    expanded_tokens = [
        NAME_ABBREVIATION_MAP.get(tok.lower(), tok).capitalize()
        if tok.lower() in NAME_ABBREVIATION_MAP
        else tok
        for tok in best_variant.split()
    ]
    return " ".join(expanded_tokens)


def _build_name_clusters(
    rows: list[IndexedRow],
    profiles: list[ColumnProfile],
) -> list[NameClusterCandidate]:
    """Extract compact phonetic/edit-distance clusters over PERSON_NAME columns."""
    clusters: list[NameClusterCandidate] = []
    cluster_idx = 0

    for profile in profiles:
        if profile.semantic_type != ColumnSemanticType.PERSON_NAME:
            continue
        counts: Counter[str] = Counter()
        for row in rows:
            val = row.values.get(profile.column_name, "").strip()
            if val:
                counts[val] += 1
        unique_variants = sorted(counts.keys())
        if len(unique_variants) < 2:
            continue

        parent = {v: v for v in unique_variants}

        def find(x: str) -> str:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i in range(len(unique_variants)):
            for j in range(i + 1, len(unique_variants)):
                va, vb = unique_variants[i], unique_variants[j]
                if _are_names_cluster_compatible(va, vb):
                    ra, rb = find(va), find(vb)
                    if ra != rb:
                        parent[rb] = ra

        grouped: dict[str, list[str]] = {}
        for v in unique_variants:
            grouped.setdefault(find(v), []).append(v)

        for members in grouped.values():
            if len(members) < 2:
                continue
            cluster_idx += 1
            sub_counts = Counter({m: counts[m] for m in members})
            variant_items = [
                VariantCountItem(variant=m, count=counts[m])
                for m in sorted(members, key=lambda x: (-counts[x], x))
            ]
            clusters.append(
                NameClusterCandidate(
                    cluster_id=f"cl_{cluster_idx:03d}",
                    column_name=profile.column_name,
                    variants=variant_items,
                    phonetic_key=_name_phonetic_key(members[0]),
                    suggested_canonical=_pick_suggested_canonical(sub_counts),
                )
            )
            if len(clusters) >= SETTINGS.max_candidate_clusters_per_call:
                return clusters
    return clusters


def _resolve_deterministic_twist(
    instruction: str,
    rows: list[IndexedRow],
    headers: list[str],
    profiles: list[ColumnProfile],
    audit: _AuditCollector,
) -> list[TwistCellPatch]:
    """Execute common deterministic twist patterns when running offline."""
    patches: list[TwistCellPatch] = []
    inst_low = instruction.lower()
    phone_cols = {p.column_name for p in profiles if p.semantic_type == ColumnSemanticType.PHONE}

    if ("drop" in inst_low or "remove" in inst_low) and "invalid phone" in inst_low:
        for row in rows:
            if row.source_row_number in audit.invalid_phone_rows:
                patches.append(
                    TwistCellPatch(
                        source_row_number=row.source_row_number,
                        column_name="__ROW__",
                        new_value="[REMOVED]",
                        drop_row=True,
                        reason="Twist rule dropped row with invalid phone number.",
                    )
                )

    if ("drop" in inst_low or "remove" in inst_low) and "test entry" in inst_low:
        for row in rows:
            if any(val.strip().lower() == "test entry" for val in row.values.values()):
                patches.append(
                    TwistCellPatch(
                        source_row_number=row.source_row_number,
                        column_name="__ROW__",
                        new_value="[REMOVED]",
                        drop_row=True,
                        reason="Twist rule dropped placeholder Test Entry row.",
                    )
                )

    if any(kw in inst_low for kw in ("branch", "department", "track", "cse", "compsci", "ece")):
        target_cols = [
            h for h in headers if any(k in h.lower() for k in ("branch", "department", "track", "dept"))
        ]
        for row in rows:
            for col in target_cols:
                val = row.values.get(col, "").strip()
                mapped = ACADEMIC_TRACK_ALIASES.get(val.lower())
                if mapped and mapped != val:
                    patches.append(
                        TwistCellPatch(
                            source_row_number=row.source_row_number,
                            column_name=col,
                            new_value=mapped,
                            drop_row=False,
                            reason=f"Twist rule standardized {col} alias '{val}' to '{mapped}'.",
                        )
                    )

    if "uppercase" in inst_low:
        target_cols = [h for h in headers if h.lower() in inst_low and h not in phone_cols]
        for row in rows:
            for col in target_cols:
                val = row.values.get(col, "")
                upper_val = val.upper()
                if upper_val and upper_val != val:
                    patches.append(
                        TwistCellPatch(
                            source_row_number=row.source_row_number,
                            column_name=col,
                            new_value=upper_val,
                            drop_row=False,
                            reason=f"Twist rule converted {col} to uppercase.",
                        )
                    )

    if "lowercase" in inst_low:
        target_cols = [h for h in headers if h.lower() in inst_low and h not in phone_cols]
        for row in rows:
            for col in target_cols:
                val = row.values.get(col, "")
                lower_val = val.lower()
                if lower_val and lower_val != val:
                    patches.append(
                        TwistCellPatch(
                            source_row_number=row.source_row_number,
                            column_name=col,
                            new_value=lower_val,
                            drop_row=False,
                            reason=f"Twist rule converted {col} to lowercase.",
                        )
                    )

    replace_match = re.search(
        r"where\s+([A-Za-z0-9_ ]+?)\s+is\s+['\"]?([^'\"]+?)\s+by\s+setting\s+([A-Za-z0-9_ ]+?)\s+to\s+([A-Za-z0-9_\-]+)",
        instruction,
        re.IGNORECASE,
    )
    if replace_match:
        cond_col_raw, cond_val, set_col_raw, target_val = (
            replace_match.group(1).strip().lower(),
            replace_match.group(2).strip().lower(),
            replace_match.group(3).strip().lower(),
            replace_match.group(4).strip(),
        )
        header_lookup = {h.lower(): h for h in headers}
        cond_col = header_lookup.get(cond_col_raw)
        set_col = header_lookup.get(set_col_raw)
        if cond_col and set_col:
            for row in rows:
                if row.values.get(cond_col, "").strip().lower() == cond_val:
                    if row.values.get(set_col, "") != target_val:
                        patches.append(
                            TwistCellPatch(
                                source_row_number=row.source_row_number,
                                column_name=set_col,
                                new_value=target_val,
                                drop_row=False,
                                reason=f"Twist rule updated {set_col} to {target_val}.",
                            )
                        )

    return patches


def _resolve_deterministically(
    clusters: list[NameClusterCandidate],
    rows: list[IndexedRow],
    headers: list[str],
    profiles: list[ColumnProfile],
    policy: CleaningPolicy,
    audit: _AuditCollector,
) -> LLMResolutionPlan:
    """Offline phonetic/frequency canonicalizer and deterministic twist resolver."""
    resolutions: list[NameClusterResolution] = []
    for cluster in clusters:
        mappings = [
            {"raw_variant": item.variant, "canonical_name": cluster.suggested_canonical}
            for item in cluster.variants
        ]
        resolutions.append(
            NameClusterResolution(
                cluster_id=cluster.cluster_id,
                should_merge=True,
                canonical_name=cluster.suggested_canonical,
                mappings=mappings,
                confidence=ConfidenceLevel.HIGH,
                rationale="Merged phonetic/spelling cluster via deterministic frequency canonicalizer.",
            )
        )

    twist_patches: list[TwistCellPatch] = []
    if policy.custom_twist_instruction and policy.custom_twist_instruction.strip():
        twist_patches = _resolve_deterministic_twist(
            policy.custom_twist_instruction.strip(), rows, headers, profiles, audit
        )

    return LLMResolutionPlan(
        name_resolutions=resolutions,
        twist_patches=twist_patches,
        global_notes="Resolved deterministically without remote LLM call.",
    )


def _format_few_shots(examples: list[dict[str, Any]]) -> str:
    blocks: list[str] = []
    for idx, ex in enumerate(examples, start=1):
        blocks.append(
            f"Example {idx} ({ex.get('title', 'Case')}):\n"
            f"Input:\n{ex.get('input_summary', '')}\n"
            f"Output JSON:\n{ex.get('expected_json', '')}"
        )
    return "\n\n".join(blocks)


def _call_gemini_resolution(
    headers: list[str],
    profiles: list[ColumnProfile],
    clusters: list[NameClusterCandidate],
    rows: list[IndexedRow],
    policy: CleaningPolicy,
) -> tuple[LLMResolutionPlan, str, int, int]:
    """Invoke Gemini Interactions API with structured JSON output and bounded retries."""
    from google import genai

    prompts = load_prompts()
    system_prompt = str(prompts["system_prompt"])
    task_template = str(prompts["task_template"])
    few_shot_block = _format_few_shots(list(prompts["few_shot_examples"]))

    sample_rows = [
        {"source_row_number": r.source_row_number, "values": r.values}
        for r in rows[: SETTINGS.max_twist_sample_rows]
    ]
    rendered_prompt = task_template.format(
        headers_json=json.dumps(headers, ensure_ascii=False),
        column_profiles_json=json.dumps(
            [p.model_dump() for p in profiles], ensure_ascii=False
        ),
        name_clusters_json=json.dumps(
            [c.model_dump() for c in clusters], ensure_ascii=False
        ),
        custom_twist_instruction=policy.custom_twist_instruction or "None",
        sample_rows_json=json.dumps(sample_rows, ensure_ascii=False),
        policy_json=policy.model_dump_json(),
        few_shot_block=few_shot_block,
    )

    client = genai.Client(api_key=SETTINGS.gemini_api_key)
    primary_model = (
        SETTINGS.reasoning_model_id
        if policy.custom_twist_instruction and len(policy.custom_twist_instruction) > 140
        else SETTINGS.primary_model_id
    )
    models_to_try = [primary_model]
    for _ in range(SETTINGS.max_api_retries):
        models_to_try.append(SETTINGS.fallback_model_id)

    last_error: Exception | None = None
    for attempt_idx, model_id in enumerate(models_to_try):
        try:
            interaction = client.interactions.create(
                model=model_id,
                input=rendered_prompt,
                system_instruction=system_prompt,
                generation_config=build_generation_config(model_id),
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": LLMResolutionPlan.model_json_schema(),
                },
                store=False,
                timeout=SETTINGS.api_timeout_seconds,
            )
            if not interaction.output_text:
                raise ValueError("Empty response text from Gemini Interactions API")
            plan = LLMResolutionPlan.model_validate_json(interaction.output_text)
            usage = getattr(interaction, "usage", None)
            in_tok = int(getattr(usage, "total_input_tokens", 0) or 0)
            out_tok = int(getattr(usage, "total_output_tokens", 0) or 0)
            if in_tok == 0:
                in_tok = max(1, len(rendered_prompt) // 4)
            if out_tok == 0:
                out_tok = max(1, len(interaction.output_text) // 4)
            return plan, model_id, in_tok, out_tok
        except Exception as exc:
            last_error = exc
            if attempt_idx < len(models_to_try) - 1 and SETTINGS.retry_backoff_seconds > 0:
                time.sleep(SETTINGS.retry_backoff_seconds * (attempt_idx + 1))

    raise RuntimeError(f"Gemini resolution exhausted retries: {last_error}")


def _resolve_clusters_and_twist(
    headers: list[str],
    profiles: list[ColumnProfile],
    clusters: list[NameClusterCandidate],
    rows: list[IndexedRow],
    policy: CleaningPolicy,
    use_mock_effective: bool,
    audit: _AuditCollector,
) -> tuple[list[IndexedRow], ExecutionMode, str, int, int]:
    """Run Gemini 4 resolution or deterministic fallback and apply validated patches."""
    needs_ai = (policy.enable_ai_name_merge and len(clusters) > 0) or bool(
        policy.custom_twist_instruction and policy.custom_twist_instruction.strip()
    )

    exec_mode = ExecutionMode.DETERMINISTIC_FALLBACK
    model_used = "deterministic-local"
    est_in_tokens = 0
    est_out_tokens = 0

    if not needs_ai:
        return rows, exec_mode, model_used, est_in_tokens, est_out_tokens

    plan: LLMResolutionPlan
    if (not use_mock_effective) and bool(SETTINGS.gemini_api_key):
        try:
            plan, model_used, est_in_tokens, est_out_tokens = _call_gemini_resolution(
                headers, profiles, clusters, rows, policy
            )
            exec_mode = ExecutionMode.LIVE_GEMINI
        except Exception:
            plan = _resolve_deterministically(clusters, rows, headers, profiles, policy, audit)
    else:
        plan = _resolve_deterministically(clusters, rows, headers, profiles, policy, audit)

    cluster_lookup = {c.cluster_id: c for c in clusters}
    variant_to_canonical: dict[tuple[str, str], tuple[str, str, ConfidenceLevel]] = {}

    for res in plan.name_resolutions:
        if not res.should_merge:
            continue
        candidate = cluster_lookup.get(res.cluster_id)
        if candidate is None:
            continue
        valid_variants = {v.variant for v in candidate.variants}
        target_canonical = _format_name_case(res.canonical_name, policy.name_case)
        if not target_canonical:
            continue
        for mapping in res.mappings:
            if mapping.raw_variant in valid_variants:
                mapped_target = _format_name_case(mapping.canonical_name, policy.name_case) or target_canonical
                variant_to_canonical[(candidate.column_name, mapping.raw_variant)] = (
                    mapped_target,
                    res.rationale,
                    res.confidence,
                )

    updated_rows: list[IndexedRow] = []
    for row in rows:
        new_vals = dict(row.values)
        for col_name, cur_val in list(new_vals.items()):
            replacement = variant_to_canonical.get((col_name, cur_val))
            if replacement is not None:
                canonical_val, rationale, conf = replacement
                if canonical_val != cur_val:
                    audit.add_change(
                        source_row_number=row.source_row_number,
                        column_name=col_name,
                        change_type=ChangeType.NAME_SPELLING_CANONICALIZED,
                        before_value=cur_val,
                        after_value=canonical_val,
                        reason=rationale,
                        confidence=conf,
                    )
                    new_vals[col_name] = canonical_val
        updated_rows.append(IndexedRow(source_row_number=row.source_row_number, values=new_vals))

    valid_row_nums = {r.source_row_number for r in updated_rows}
    valid_headers = set(headers)
    rows_to_drop: set[int] = set()
    cell_patches: dict[tuple[int, str], TwistCellPatch] = {}

    for patch in plan.twist_patches:
        if patch.source_row_number not in valid_row_nums:
            continue
        if patch.drop_row or patch.column_name == "__ROW__":
            rows_to_drop.add(patch.source_row_number)
            audit.add_change(
                source_row_number=patch.source_row_number,
                column_name="__ROW__",
                change_type=ChangeType.TWIST_RULE_APPLIED,
                before_value="[ROW]",
                after_value="[REMOVED]",
                reason=patch.reason,
            )
        elif patch.column_name in valid_headers:
            cell_patches[(patch.source_row_number, patch.column_name)] = patch

    final_rows: list[IndexedRow] = []
    for row in updated_rows:
        if row.source_row_number in rows_to_drop:
            continue
        new_vals = dict(row.values)
        for col_name in headers:
            patch = cell_patches.get((row.source_row_number, col_name))
            if patch is not None and patch.new_value != new_vals.get(col_name, ""):
                old_val = new_vals.get(col_name, "")
                new_vals[col_name] = patch.new_value
                audit.add_change(
                    source_row_number=row.source_row_number,
                    column_name=col_name,
                    change_type=ChangeType.TWIST_RULE_APPLIED,
                    before_value=old_val,
                    after_value=patch.new_value,
                    reason=patch.reason,
                )
        final_rows.append(IndexedRow(source_row_number=row.source_row_number, values=new_vals))

    return final_rows, exec_mode, model_used, est_in_tokens, est_out_tokens


def _rows_are_duplicates(
    row_a: IndexedRow,
    row_b: IndexedRow,
    headers: list[str],
    profiles: list[ColumnProfile],
    invalid_phone_rows: set[int],
) -> bool:
    """Determine if two post-normalization rows represent the same entity/submission."""
    sem_groups: dict[ColumnSemanticType, list[str]] = {t: [] for t in ColumnSemanticType}
    for p in profiles:
        sem_groups[p.semantic_type].append(p.column_name)

    exact_pairs = [
        (row_a.values.get(h, "").strip().lower(), row_b.values.get(h, "").strip().lower())
        for h in headers
    ]
    if all(va == vb for va, vb in exact_pairs):
        return True

    for col in sem_groups[ColumnSemanticType.EMAIL]:
        va = row_a.values.get(col, "").strip().lower()
        vb = row_b.values.get(col, "").strip().lower()
        if va and vb and va == vb:
            return True

    for col in sem_groups[ColumnSemanticType.IDENTIFIER]:
        va = row_a.values.get(col, "").strip().lower()
        vb = row_b.values.get(col, "").strip().lower()
        if va and vb and va == vb:
            return True

    name_cols = sem_groups[ColumnSemanticType.PERSON_NAME]
    for col in sem_groups[ColumnSemanticType.PHONE]:
        if (
            row_a.source_row_number in invalid_phone_rows
            or row_b.source_row_number in invalid_phone_rows
        ):
            continue
        va = row_a.values.get(col, "").strip()
        vb = row_b.values.get(col, "").strip()
        if va and vb and va == vb:
            if not name_cols:
                return True
            names_compatible = True
            for ncol in name_cols:
                na = row_a.values.get(ncol, "").strip().lower()
                nb = row_b.values.get(ncol, "").strip().lower()
                if na and nb and SequenceMatcher(None, na, nb).ratio() < 0.75:
                    names_compatible = False
                    break
            if names_compatible:
                return True

    if name_cols:
        name_matches = all(
            (row_a.values.get(c, "").strip().lower() == row_b.values.get(c, "").strip().lower())
            and bool(row_a.values.get(c, "").strip())
            for c in name_cols
        )
        if name_matches:
            has_conflict = False
            shared_secondary = False
            for col in headers:
                if col in name_cols:
                    continue
                va = row_a.values.get(col, "").strip().lower()
                vb = row_b.values.get(col, "").strip().lower()
                if va and vb:
                    if va == vb:
                        shared_secondary = True
                    elif col in (
                        sem_groups[ColumnSemanticType.EMAIL]
                        + sem_groups[ColumnSemanticType.PHONE]
                        + sem_groups[ColumnSemanticType.IDENTIFIER]
                    ):
                        has_conflict = True
                        break
            if (not has_conflict) and shared_secondary:
                return True

    return False


def _deduplicate_rows(
    rows: list[IndexedRow],
    headers: list[str],
    profiles: list[ColumnProfile],
    policy: CleaningPolicy,
    audit: _AuditCollector,
) -> list[IndexedRow]:
    """Group composite duplicates, backfill missing cells, and drop redundant rows."""
    if len(rows) <= 1:
        return rows

    n = len(rows)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(n):
        for j in range(i + 1, n):
            if _rows_are_duplicates(
                rows[i], rows[j], headers, profiles, audit.invalid_phone_rows
            ):
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[rj] = ri

    groups: dict[int, list[IndexedRow]] = {}
    for idx, row in enumerate(rows):
        groups.setdefault(find(idx), []).append(row)

    result_rows: list[IndexedRow] = []
    for group in groups.values():
        if len(group) == 1:
            result_rows.append(group[0])
            continue

        if policy.dedup_strategy == DedupStrategy.FLAG_ONLY:
            survivor = group[0]
            result_rows.append(survivor)
            for dup in group[1:]:
                audit.add_change(
                    source_row_number=dup.source_row_number,
                    column_name="__ROW__",
                    change_type=ChangeType.INVALID_VALUE_FLAGGED,
                    before_value=str(dup.values),
                    after_value=str(dup.values),
                    reason=f"Flagged duplicate of row {survivor.source_row_number} (FLAG_ONLY).",
                    confidence=ConfidenceLevel.HIGH,
                    matched_source_row=survivor.source_row_number,
                )
                result_rows.append(dup)
            continue

        if policy.dedup_strategy == DedupStrategy.KEEP_FIRST:
            survivor = group[0]
        elif policy.dedup_strategy == DedupStrategy.KEEP_LAST:
            survivor = group[-1]
        else:
            survivor = max(
                group,
                key=lambda r: (
                    sum(1 for h in headers if r.values.get(h, "").strip() != ""),
                    -r.source_row_number,
                ),
            )

        survivor_vals = dict(survivor.values)
        if policy.dedup_strategy == DedupStrategy.KEEP_MOST_COMPLETE:
            for donor in group:
                if donor.source_row_number == survivor.source_row_number:
                    continue
                for col in headers:
                    if not survivor_vals.get(col, "").strip():
                        donor_val = donor.values.get(col, "").strip()
                        if donor_val:
                            survivor_vals[col] = donor_val
                            audit.add_change(
                                source_row_number=survivor.source_row_number,
                                column_name=col,
                                change_type=ChangeType.DUPLICATE_FIELD_BACKFILLED,
                                before_value="",
                                after_value=donor_val,
                                reason=(
                                    f"Backfilled empty {col} from duplicate row "
                                    f"{donor.source_row_number}."
                                ),
                                matched_source_row=donor.source_row_number,
                            )

        result_rows.append(
            IndexedRow(source_row_number=survivor.source_row_number, values=survivor_vals)
        )
        for dup in group:
            if dup.source_row_number == survivor.source_row_number:
                continue
            audit.add_change(
                source_row_number=dup.source_row_number,
                column_name="__ROW__",
                change_type=ChangeType.DUPLICATE_ROW_REMOVED,
                before_value=", ".join(dup.values.get(h, "") for h in headers),
                after_value="[REMOVED]",
                reason=f"Removed duplicate of surviving row {survivor.source_row_number}.",
                matched_source_row=survivor.source_row_number,
            )

    result_rows.sort(key=lambda r: r.source_row_number)
    return result_rows


def _serialize_csv(headers: list[str], rows: list[IndexedRow]) -> str:
    """Serialize cleaned rows into an RFC-4180 CSV string."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(headers)
    for row in rows:
        writer.writerow([row.values.get(h, "") for h in headers])
    return buf.getvalue()


def clean_csv(request: CleanCsvRequest) -> CleanCsvResponse:
    """Execute the full 6-stage Messy CSV Cleaner pipeline synchronously."""
    start_perf = time.perf_counter()
    use_mock_effective = SETTINGS.use_mock or request.force_mock

    if use_mock_effective:
        cached = _lookup_mock_cache(request, start_perf)
        if cached is not None:
            return cached

    audit = _AuditCollector()
    headers, indexed_rows, raw_row_count = _ingest_csv(request.raw_csv, request.policy, audit)
    profiles = _profile_columns(headers, indexed_rows, request.policy)
    normalized_rows = _normalize_cells(indexed_rows, profiles, request.policy, audit)
    clusters = _build_name_clusters(normalized_rows, profiles)
    resolved_rows, exec_mode, model_used, in_tok, out_tok = _resolve_clusters_and_twist(
        headers, profiles, clusters, normalized_rows, request.policy, use_mock_effective, audit
    )
    deduped_rows = _deduplicate_rows(resolved_rows, headers, profiles, request.policy, audit)
    cleaned_csv_text = _serialize_csv(headers, deduped_rows)
    elapsed_ms = round((time.perf_counter() - start_perf) * 1000.0, 2)

    summary = CleaningSummaryMetrics(
        raw_row_count=raw_row_count,
        cleaned_row_count=len(deduped_rows),
        blank_rows_removed=audit.blank_rows_removed,
        duplicate_rows_removed=audit.duplicate_rows_removed,
        dates_normalized=audit.dates_normalized,
        ambiguous_dates_resolved=audit.ambiguous_dates_resolved,
        phones_normalized=audit.phones_normalized,
        names_canonicalized=audit.names_canonicalized,
        twist_actions_applied=audit.twist_actions_applied,
        invalid_values_flagged=audit.invalid_values_flagged,
        total_changes=len(audit.changes),
        latency_ms=elapsed_ms,
        estimated_input_tokens=in_tok,
        estimated_output_tokens=out_tok,
    )

    return CleanCsvResponse(
        request_id=f"req_{uuid.uuid4().hex[:12]}",
        scenario_id=request.scenario_id,
        execution_mode=exec_mode,
        model_used=model_used,
        headers=headers,
        cleaned_rows=[row.values for row in deduped_rows],
        cleaned_csv=cleaned_csv_text,
        changes=audit.changes,
        warnings=audit.warnings,
        column_profiles=profiles,
        summary=summary,
        applied_policy=request.policy,
    )


async def clean_csv_async(request: CleanCsvRequest) -> CleanCsvResponse:
    """Async wrapper for FastAPI endpoints."""
    return await asyncio.to_thread(clean_csv, request)
```

#### 3. [data/seed_data/catalog.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/seed_data/catalog.json)
```json
[
  {
    "scenario_id": "hackathon_registrations",
    "title": "Hackathon Registrations",
    "description": "Mixed DMY/ISO/named dates, 03/04/2026 ambiguity, +91/0/bare phones, invalid short phone, blank rows, name typos (Raahul/Mohd), distinct Aman vs Amit guardrail, and incomplete duplicates.",
    "filename": "hackathon_registrations.csv",
    "recommended_twist": "Normalize Branch codes (CSE/CS/CompSci -> Computer Science, ECE -> Electronics) and drop rows with invalid phone numbers."
  },
  {
    "scenario_id": "club_attendance_sheet",
    "title": "Club Attendance Sheet",
    "description": "All-ambiguous slash dates (03/04/2026, 05/06/2026, 02/03/2026) triggering DMY tie-breaker warnings, mixed phone prefixes, blank row, and phonetic name variants.",
    "filename": "club_attendance_sheet.csv",
    "recommended_twist": "Convert Hostel values to uppercase and standardize Roll_Number prefixes to uppercase."
  },
  {
    "scenario_id": "placement_drive_contacts",
    "title": "Placement Drive Contacts",
    "description": "Unambiguous MDY clues (03/24/2005, 04/19/2005) resolving 03/04/2005 as March 4, international +1 phone alongside +91 numbers, uppercase emails, and Ananya Iyar/Iyer duplicate.",
    "filename": "placement_drive_contacts.csv",
    "recommended_twist": "Standardize Department aliases (CS/CSE -> Computer Science, IT -> Information Technology)."
  },
  {
    "scenario_id": "hostel_mess_messy_export",
    "title": "Hostel Mess Rebate Export",
    "description": "Consecutive blank/whitespace rows, invalid calendar date 31/02/2026 flagged cleanly, leading-zero vs +91 phone duplicates, and Karaan/Karan Malhotra rebate merge.",
    "filename": "hostel_mess_messy_export.csv",
    "recommended_twist": "Flag any row where Status is Pending Review by setting Status to PENDING_APPROVAL."
  }
]
```

#### 4. [data/seed_data/hackathon_registrations.csv](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/seed_data/hackathon_registrations.csv)
```csv
Student Name,Mobile,Registration Date,Email,Branch,Team
Raahul Sharma,+91 98765-43210,24/03/2026,RAHUL.SHARMA@COLLEGE.EDU,CSE,ByteBuilders
,,,,,
  rahul   sharma ,9876543210,2026-03-24,rahul.sharma@college.edu,CS,
Priyaa Verma,09876511223,18-03-2026,priya.verma@campus.in,ECE,
Priya Verma,(+91) 98765 11223,3rd Apr 2026,PRIYA.VERMA@CAMPUS.IN,ECE,SparkOps
   
Mohd Aman,91 9123456780,03/04/2026,aman.m@college.edu,CompSci,CodeCraft
Mohammed Aman,+919123456780,2026-04-03,,CSE,CodeCraft
Aman Gupta,9811122334,April 2, 2026,aman.gupta@college.edu,IT,DataNinjas
Amit Gupta,9811122335,2026-04-02,amit.gupta@college.edu,IT,CloudCrew
Neha Singh,98765,2026-03-21,neha.singh@college.edu,ECE,InvalidPhoneTeam
```

#### 5. [data/seed_data/club_attendance_sheet.csv](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/seed_data/club_attendance_sheet.csv)
```csv
Full_Name,Contact No.,Session_Date,Roll_Number,Hostel
Aarav Patel,9820112233,03/04/2026,bt24cse011,aryabhatta
Arav Patel,+91 98201-12233,03/04/2026,BT24CSE011,
,,,,
Sneha Nair,09845098450,05/06/2026,bt24ece042,gargi
Sneha Nayar,+919845098450,05/06/2026,,Gargi
Rohan Kulkarni,91 9765432109,02/03/2026,bt24me019,cv raman
```

#### 6. [data/seed_data/placement_drive_contacts.csv](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/seed_data/placement_drive_contacts.csv)
```csv
Candidate,WhatsApp,DOB,College_Email,CGPA,Department
Ananya Iyar,+91 9900112233,03/24/2005,ANANYA.IYER@CAMPUS.EDU,8.9,CS
Ananya Iyer,9900112233,03/24/2005,ananya.iyer@campus.edu,,CSE
Devika Menon,+1 (415) 555-0199,03/04/2005,devika.menon@campus.edu,9.2,IT
Vikram Joshi,09811223344,04/19/2005,VIKRAM.JOSHI@CAMPUS.EDU,8.4,ECE
```

#### 7. [data/seed_data/hostel_mess_messy_export.csv](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/seed_data/hostel_mess_messy_export.csv)
```csv
Resident,Phone Number,Applied On,Room,Status
Karaan Malhotra,09988776655,14/03/2026,H4-208,Approved
   ,   ,   ,   ,   

Karan Malhotra,+91-99887 76655,2026-03-14,H4-208,
Meera Krishnan,9871234560,31/02/2026,H2-104,Pending Review
Siddharth Rao,+91 9871234561,03/04/2026,H1-312,Pending Review
```

---

### Summary & Verification
- **Created:** `prompts/prompts.yaml`, `src/pipeline.py`, `data/seed_data/catalog.json`, and 4 messy student CSV seed files.
- **Verification Output:**
  - `hackathon_registrations`: `raw=11 -> cleaned=6, changes=33, warnings=1, mode=DETERMINISTIC_FALLBACK` (verified blank rows removed, `03/04/2026` ambiguity warning, `Raahul` -> `Rahul`, and `Aman Gupta` kept separate from `Amit Gupta`).
  - `club_attendance_sheet`: `raw=6 -> cleaned=4, changes=17, warnings=5, mode=DETERMINISTIC_FALLBACK`.
  - `placement_drive_contacts`: `raw=4 -> cleaned=3, changes=20, warnings=1, mode=DETERMINISTIC_FALLBACK` (verified column-wide `MDY` inference resolved `03/04/2005` -> `2005-03-04`).
  - `hostel_mess_messy_export`: `raw=6 -> cleaned=3, changes=11, warnings=1, mode=DETERMINISTIC_FALLBACK` (verified `31/02/2026` flagged cleanly).
  - Ad-hoc unseen CSV + custom Twist test passed (`VERDICT: PASS`).

Reply **"next"** to start **Wave 3** (`design-system/MASTER.md`, `src/app.py`, `data/mock_responses.json`, `requirements.txt`, `.env.example`, `.gitignore`).

---

## Turn 7 — User  
*2026-12-01T09:29:04Z*

these are the references for the frontend you can use your recommendtion for the transitions and other things , make sure the frontend is super smooth 60fps and fast , and start the wave 3

---

## Turn 8 — User  
*2026-12-01T09:31:28Z*

make a new repo named messy csv cleaner and push the project in it

### Assistant

Local Git repository is initialized and all current project files are committed on `main`:

- Added [.gitignore](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.gitignore) (excluding `.env`, `__pycache__/`, virtualenvs, `node_modules/`, caches, and OS/editor artifacts).
- Initialized Git on `main` (`git init -b main`) and committed **16 files** (`2900` insertions) in commit `7aefe01` (`7aefe0116cf99bfd9721f62188775294f156e17c`), including `.agents/rules/sprint-skill-routing.md`, `data/seed_data/`, `design-system/`, `docs/`, `prompts/`, and `src/`.
- Verified `git status` reports `On branch main` / `nothing to commit, working tree clean`.

### Remote GitHub Repository & Push

I could not create the remote GitHub repository automatically because `gh` (GitHub CLI) is not installed, `GITHUB_TOKEN`/`GH_TOKEN` are not set in the environment, and no GitHub plugin is installed.

Note that GitHub repository names use hyphens instead of spaces (e.g., `messy-csv-cleaner`). Choose either option to finish pushing:

1. **Fastest (using your existing Git Credential Manager):**
   - Create a new empty repository named `messy-csv-cleaner` at https://github.com/new (leave **Add a README** and **.gitignore** unchecked).
   - Paste the HTTPS repository URL here (e.g. `https://github.com/<username>/messy-csv-cleaner.git`), and I will run `git remote add origin <url>` and `git push -u origin main`.
2. **Via GitHub CLI (`gh`):**
   - Reply if you want me to install `gh` (`winget install --id GitHub.cli`) and whether you want the repo `public` or `private`; once you sign in with `gh auth login`, I will create `messy-csv-cleaner` and push directly.

---

## Turn 9 — User  
*2026-12-01T09:35:43Z*

how to share this antigravity chat with my friend

### Assistant

Antigravity stores conversations locally, so there isn't a built-in public "share link" button. You can share this chat with your friend in three ways:

1. **Send the transcript file directly:**
   - Compact log: [transcript.jsonl](file:///C:/Users/ankit/.gemini/antigravity/brain/2ff49b3d-412c-4ccb-b818-a86b3dd434d7/.system_generated/logs/transcript.jsonl)
   - Full log: [transcript_full.jsonl](file:///C:/Users/ankit/.gemini/antigravity/brain/2ff49b3d-412c-4ccb-b818-a86b3dd434d7/.system_generated/logs/transcript_full.jsonl)
2. **Export as readable Markdown:** If you want, I can convert the key messages and code from this session into a clean `.md` file that's easy to read or send on WhatsApp/Discord.
3. **Share the GitHub repo:** Once you push `messy-csv-cleaner` to GitHub, your friend will get all the generated code, `docs/PLAN.md`, `docs/ARCHITECTURE.md`, and `prompts/prompts.yaml` directly.

### Assistant

### Wave 3 Files Created

#### 1. [design-system/MASTER.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/design-system/MASTER.md)
- Generated base tokens via `ui-ux-pro-max` ([design-system/cleancsv/MASTER.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/design-system/cleancsv/MASTER.md)) and aligned [design-system/MASTER.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/design-system/MASTER.md) to your 4 **CleanCSV** reference screens:
  - Midnight-navy sidebar (`#0F172A`), emerald primary (`#059669` / `#10B981`), cool-mint canvas (`#F4FAF7`), semantic soft-tinted issue tokens (blue/rose/violet/emerald/amber), and full `[data-theme="dark"]` palette.
  - GPU-only 60fps transitions (`transform`, `opacity`, SVG `stroke-dashoffset`), `prefers-reduced-motion` support, and `tabular-nums`.

#### 2. [src/static/index.html](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/static/index.html)
Self-contained 60fps single-page frontend faithfully implementing all 4 views from your references:
- **Home / Upload View:** Glass pill navbar, hero with `"From Messy -> To Clean"` vector diagram, drag-and-drop CSV dropzone, expandable raw CSV paste box, and 4 one-click seed dataset presets (`GET /api/seeds`).
- **Data Preview & Analysis:** Midnight-navy sidebar shell, File Loaded + 4 semantic issue KPI cards, searchable Raw Data table (capped at 200 visible rows with `"Show All"`), and animated SVG Quality Donut Ring.
- **Cleaning Analysis & Twist Studio:** Sparkline KPIs, post-clean Quality Donut, Before-vs-After grouped bar chart, Cleaning Policy selectors, and **Live Competition Twist** box with 1-click `"Apply Recommended Twist"`.
- **Cleaning Report & Export:** Success banner with latency/model/row metrics, **Ambiguity Warnings** callout (e.g., `03/04/2026`), Grouped Summary vs. All Cell Changes toggleable log, diff-highlighted Cleaned Data preview, and 1-click CSV / Audit JSON download & clipboard copy.

#### 3. [src/app.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/app.py)
```python
"""FastAPI server and single-screen CleanCSV entrypoint."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, Response

from src.config import SETTINGS
from src.pipeline import clean_csv_async, list_seed_scenarios, load_seed_csv
from src.schemas import CleanCsvRequest, CleanCsvResponse, SeedScenarioMeta

STATIC_INDEX_PATH: Path = Path(__file__).resolve().parent / "static" / "index.html"

app = FastAPI(
    title="CleanCSV — Messy CSV Cleaner API",
    description="Hybrid deterministic + Gemini 4 CSV cleaning and cell-level audit API.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@lru_cache(maxsize=1)
def _read_index_html() -> str:
    if not STATIC_INDEX_PATH.exists():
        raise FileNotFoundError(f"Frontend entrypoint missing: {STATIC_INDEX_PATH}")
    return STATIC_INDEX_PATH.read_text(encoding="utf-8")


@app.get("/", response_class=HTMLResponse)
async def serve_home() -> HTMLResponse:
    """Serve the 60fps CleanCSV single-page frontend."""
    return HTMLResponse(content=_read_index_html())


@app.get("/api/health")
async def health_check() -> dict[str, Any]:
    """Return runtime health and active model/mock configuration."""
    return {
        "status": "ok",
        "use_mock": SETTINGS.use_mock,
        "primary_model_id": SETTINGS.primary_model_id,
        "fallback_model_id": SETTINGS.fallback_model_id,
        "reasoning_model_id": SETTINGS.reasoning_model_id,
        "has_api_key": bool(SETTINGS.gemini_api_key),
    }


@app.get("/api/seeds", response_model=list[SeedScenarioMeta])
async def get_seeds() -> list[SeedScenarioMeta]:
    """List pre-loaded messy CSV seed presets from data/seed_data/."""
    return list_seed_scenarios()


@app.get("/api/seeds/{scenario_id}")
async def get_seed_by_id(scenario_id: str) -> dict[str, Any]:
    """Fetch metadata and raw CSV content for a single seed scenario."""
    scenarios = {item.scenario_id: item for item in list_seed_scenarios()}
    meta = scenarios.get(scenario_id)
    if meta is None:
        raise HTTPException(status_code=404, detail=f"Unknown seed scenario: {scenario_id}")
    try:
        raw_csv = load_seed_csv(scenario_id)
    except (FileNotFoundError, KeyError) as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {
        "scenario": meta.model_dump(),
        "raw_csv": raw_csv,
        "size_bytes": len(raw_csv.encode("utf-8")),
    }


@app.post("/api/clean", response_model=CleanCsvResponse)
async def clean_csv_endpoint(request: CleanCsvRequest) -> CleanCsvResponse:
    """Execute the 6-stage CSV cleaning pipeline and return structured audit response."""
    try:
        return await clean_csv_async(request)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/export/csv")
async def export_cleaned_csv(request: CleanCsvRequest) -> Response:
    """Return cleaned CSV directly as a downloadable text/csv attachment."""
    try:
        result = await clean_csv_async(request)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return Response(
        content=result.cleaned_csv,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="cleaned_data.csv"'},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.app:app", host=SETTINGS.app_host, port=SETTINGS.app_port, reload=False)
```

#### 4. [data/mock_responses.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/mock_responses.json)
- Programmatically generated from `src.pipeline.clean_csv` and validated against `MockCacheCatalog`: **4** `responses_by_scenario` entries + **8** `responses_by_hash` entries (covering default and recommended-twist runs for all 4 seed datasets).

#### 5. [requirements.txt](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/requirements.txt)
```text
fastapi==0.135.1
uvicorn==0.41.0
pydantic==2.12.5
PyYAML==6.0.3
python-dotenv==1.2.2
google-genai==2.8.0
httpx==0.28.1
```

#### 6. [.env.example](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.env.example)
```ini
# Gemini API Credentials (required only when USE_MOCK=false)
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_API_VERSION=v1

# Live-Demo Safety Toggle (true = serve cached/deterministic responses without network calls)
USE_MOCK=true

# Model Routing (Single Source of Truth in src/config.py)
PRIMARY_MODEL_ID=gemini-4-hydrogen
FALLBACK_MODEL_ID=gemini-3.5-flash-lite
REASONING_MODEL_ID=gemini-4-argon

# Generation & Timeout Parameters
DEFAULT_TEMPERATURE=0.0
MAX_OUTPUT_TOKENS=4096
API_TIMEOUT_SECONDS=18.0
MAX_API_RETRIES=2

# Web Server Settings
APP_HOST=127.0.0.1
APP_PORT=8000
```

#### 7. [.gitignore](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.gitignore)
```gitignore
# Secrets & environment
.env
.env.local
.env.*.local
!.env.example

# Python
__pycache__/
*.py[cod]
*$py.class
.venv/
venv/
env/
*.egg-info/
dist/
build/
.pytest_cache/
.mypy_cache/
.ruff_cache/

# Node / Frontend
node_modules/

# OS / Editor / Local Artifacts
.DS_Store
Thumbs.db
.vscode/
.idea/
exports/
*.log
*.tmp
```

---

### Verification & Local Launch
- **Checks:** `MockCacheCatalog` validated (4 scenarios, 8 hashes), FastAPI `TestClient` passed `/`, `/api/health`, `/api/seeds`, `/api/seeds/hackathon_registrations`, `/api/clean` (both `MOCK_CACHE` and unseen live CSV), and `/api/export/csv`, and `node --check` passed on the inline script (`VERDICT: PASS`).
- **Launch locally anytime:**
  ```powershell
  python -m uvicorn src.app:app --reload
  ```
  Then open `http://127.0.0.1:8000`.

Reply **"next"** to proceed to **Wave 4** (`eval/golden_dataset.json`, `eval/run_eval.py`, `DEMO_SCRIPT.md`, `README.md`).

---

## Turn 10 — User  
*2026-12-01T09:37:18Z*

how to run the frontend?

### Assistant

From the project folder (`MESSY CSV CLEANER`), run:

```powershell
python -m uvicorn src.app:app --reload
```

Then open your browser to:
**http://127.0.0.1:8000**

*(Note: FastAPI serves both the backend API and the CleanCSV frontend from [src/static/index.html](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/static/index.html) on that single URL—no separate `npm` or frontend server needed.)*

---

## Turn 11 — User  
*2026-12-01T09:38:07Z*

complete the wave 4

---

## Turn 12 — User  
*2026-12-01T09:39:53Z*

give a prompt to check whether all the functions are working or not if not working fix them

### Assistant

You can copy-paste this prompt directly into a chat/agent session:

```text
Audit and verify every function, endpoint, and pipeline stage in this Messy CSV Cleaner repository (`src/config.py`, `src/schemas.py`, `src/pipeline.py`, `src/app.py`, `prompts/prompts.yaml`, and `data/seed_data/`).

### Verification Checklist
1. **Static & Contract Checks**
   - Verify all imports, Pydantic v2 schemas, config loaders, and `prompts/prompts.yaml` bindings load with zero errors.
   - Check that no functions are stubbed (`TODO`, `pass`, `...`, hardcoded mock outputs where real logic belongs).

2. **End-to-End Functional Tests (Run Real Code — Don't Just Read)**
   - Run the cleaning pipeline against every CSV in `data/seed_data/` in both `USE_MOCK=True` and deterministic/fallback paths.
   - Write and execute targeted tests covering all Problem #08 edge cases:
     - Mixed date formats (ISO, `DD-MM-YYYY`, `Month DD YYYY`, etc.)
     - Ambiguous dates like `03/04/2026` (column-wide disambiguation + explicit ambiguity flags in the change report)
     - Phone numbers with and without `+91`, spaces, hyphens, leading `0`, and invalid phone lengths
     - Spelling variations, inconsistent casing, and extra whitespace in names
     - Exact and normalized near-duplicate rows (confirming row preservation vs. drop logs)
     - Completely blank rows and malformed/empty CSV inputs
     - Custom live-twist rules (e.g., extra column cleanup or formatting rule)
     - Complete change report accuracy (every mutation logged with row, column, old value, new value, and reason)
   - If `src/app.py` / API endpoints exist, test every route (`GET`/`POST`, file upload, raw CSV paste, export endpoints) with FastAPI `TestClient` or live HTTP calls.

3. **Fix & Re-Verify**
   - For every broken function, failing edge case, schema mismatch, or silent bug: diagnose the root cause, apply a clean minimal fix without breaking existing contracts, and re-run all tests until 100% pass.

### Required Output Format
- **Status Table:** Each module/function/edge case (`PASS` or `FIXED` with root cause).
- **Fixes Made:** Exact files and lines changed.
- **Verification Proof:** Raw test command and final passing output.
```

If you want, just say **"run this now"** and I'll execute this full audit & fix directly on your current files!

### Assistant

All **4 Waves** of the **CleanCSV (Messy CSV Cleaner)** repository are complete and verified.

### Bug Caught & Fixed by Wave 4 Evals
- During the initial `eval/run_eval.py` run, `std_02_duplicates_backfill` and `std_04_email_and_whitespace` caught a real column-profiling bug in `_classify_column` ([src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py#L452-L457)): columns with `NON_PERSON_NAME_HINTS` headers (such as `Team` and `Club`) fell back to `PERSON_NAME` when `unique_ratio > 0.65`, altering camelCase team names (`AlphaCoders` -> `Alphacoders`, `ByteBuilders` -> `Bytebuilders`).
- Fixed with `if has_non_person_hint or (unique_ratio <= 0.65 and avg_words <= 3.0):` in [src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py#L452) and regenerated [data/mock_responses.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/mock_responses.json).

---

### Wave 4 Deliverables

#### 1. [eval/golden_dataset.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/eval/golden_dataset.json)
18 schema-validated `EvalTestCase` scenarios (`force_mock: false` so every test exercises the real pipeline):
- **Standard (`6`):** Mixed dates & `+91`/0/bare phones, duplicate backfill (`KEEP_MOST_COMPLETE`), typo/abbreviation canonicalization (`Raahul` / `Mohd`), email & whitespace cleanup, `E164`/`UPPER` policy override, `FLAG_ONLY` dedup.
- **Edge Cases (`7`):** `03/04/2026` DMY inference, `03/04/2005` MDY inference, all-ambiguous slash dates (`DMY` tie-breaker), lookalike name protection (`Aman` vs `Amit Gupta`, `Rohan` vs `Sohan Patel`), multiple blank/comma-only rows, international `+1` alongside `+91`, UTF-8 BOM + `;` delimiter + unseen headers.
- **Adversarial (`5`):** Impossible date `31/02/2026`, invalid short/non-numeric phones (`98765`, `not-a-phone`), quoted commas + ragged rows, live Twist rule (`Branch` normalization + dropping invalid-phone rows), header-only CSV with blank line.

#### 2. [eval/run_eval.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/eval/run_eval.py)
```python
"""Automated golden-dataset evaluation runner for Messy CSV Cleaner."""

from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

from src.config import SETTINGS
from src.pipeline import clean_csv
from src.schemas import EvalCaseResult, EvalDatasetFile, EvalSuiteReport, EvalTestCase


def _percentile(sorted_values: list[float], pct: float) -> float:
    """Compute nearest-rank percentile over a sorted list of numeric values."""
    if not sorted_values:
        return 0.0
    rank = max(1, math.ceil((pct / 100.0) * len(sorted_values)))
    return round(sorted_values[rank - 1], 2)


def _evaluate_case(case: EvalTestCase) -> EvalCaseResult:
    """Run one EvalTestCase against clean_csv and verify every rubric assertion."""
    failures: list[str] = []
    resp = clean_csv(case.request)
    a = case.assertions

    if a.expected_cleaned_row_count is not None:
        if resp.summary.cleaned_row_count != a.expected_cleaned_row_count:
            failures.append(
                f"cleaned_row_count={resp.summary.cleaned_row_count} "
                f"(expected {a.expected_cleaned_row_count})"
            )

    if resp.summary.blank_rows_removed < a.min_blank_rows_removed:
        failures.append(
            f"blank_rows_removed={resp.summary.blank_rows_removed} "
            f"(expected >= {a.min_blank_rows_removed})"
        )

    if resp.summary.duplicate_rows_removed < a.min_duplicates_removed:
        failures.append(
            f"duplicate_rows_removed={resp.summary.duplicate_rows_removed} "
            f"(expected >= {a.min_duplicates_removed})"
        )

    if resp.summary.ambiguous_dates_resolved < a.min_ambiguous_dates_resolved:
        failures.append(
            f"ambiguous_dates_resolved={resp.summary.ambiguous_dates_resolved} "
            f"(expected >= {a.min_ambiguous_dates_resolved})"
        )

    observed_types = {ch.change_type for ch in resp.changes}
    for req_type in a.required_change_types:
        if req_type not in observed_types:
            failures.append(f"missing required change_type {req_type.value}")

    for needle in a.must_contain_substrings_in_csv:
        if needle not in resp.cleaned_csv:
            failures.append(f"cleaned_csv missing substring {needle!r}")

    for forbidden in a.must_not_contain_substrings_in_csv:
        if forbidden in resp.cleaned_csv:
            failures.append(f"cleaned_csv contained forbidden substring {forbidden!r}")

    for cell_check in a.expected_cells:
        if cell_check.row_index >= len(resp.cleaned_rows):
            failures.append(
                f"row_index {cell_check.row_index} out of bounds "
                f"(len={len(resp.cleaned_rows)})"
            )
            continue
        actual = resp.cleaned_rows[cell_check.row_index].get(cell_check.column_name)
        if actual != cell_check.expected_value:
            failures.append(
                f"cell[{cell_check.row_index}][{cell_check.column_name}]={actual!r} "
                f"(expected {cell_check.expected_value!r})"
            )

    tokens = resp.summary.estimated_input_tokens + resp.summary.estimated_output_tokens
    return EvalCaseResult(
        case_id=case.case_id,
        category=case.category,
        is_passed=(len(failures) == 0),
        execution_mode=resp.execution_mode,
        latency_ms=resp.summary.latency_ms,
        estimated_tokens=tokens,
        failure_reasons=failures,
    )


def run_evaluation(dataset_path: Path | None = None) -> EvalSuiteReport:
    """Execute all golden dataset cases and aggregate metrics into EvalSuiteReport."""
    target = dataset_path or SETTINGS.golden_dataset_path
    dataset = EvalDatasetFile.model_validate_json(target.read_text(encoding="utf-8"))

    results = [_evaluate_case(case) for case in dataset.cases]
    total = len(results)
    passed = sum(1 for r in results if r.is_passed)
    latencies = sorted(r.latency_ms for r in results)
    pass_rate = round((passed / total) * 100.0, 2) if total else 0.0

    return EvalSuiteReport(
        total_cases=total,
        passed_cases=passed,
        pass_rate_pct=pass_rate,
        p50_latency_ms=_percentile(latencies, 50.0),
        p95_latency_ms=_percentile(latencies, 95.0),
        total_estimated_tokens=sum(r.estimated_tokens for r in results),
        results=results,
    )


def _print_table(report: EvalSuiteReport) -> None:
    print(f"{'CASE ID':<38} {'CATEGORY':<12} {'STATUS':<7} {'LAT(ms)':>8}  {'MODE'}")
    print("-" * 88)
    cat_totals: dict[str, list[bool]] = defaultdict(list)
    for r in report.results:
        cat_totals[r.category].append(r.is_passed)
        status = "PASS" if r.is_passed else "FAIL"
        print(
            f"{r.case_id:<38} {r.category:<12} {status:<7} {r.latency_ms:>8.2f}  {r.execution_mode.value}"
        )
        for reason in r.failure_reasons:
            print(f"    -> {reason}")

    print("-" * 88)
    print(
        f"Pass Rate : {report.passed_cases}/{report.total_cases} ({report.pass_rate_pct:.2f}%)"
    )
    for cat in ("standard", "edge_case", "adversarial"):
        outcomes = cat_totals.get(cat, [])
        cat_pass = sum(1 for ok in outcomes if ok)
        print(f"  - {cat:<11}: {cat_pass}/{len(outcomes)}")
    print(f"p50 Latency: {report.p50_latency_ms:.2f} ms")
    print(f"p95 Latency: {report.p95_latency_ms:.2f} ms")
    print(f"Est. Tokens: {report.total_estimated_tokens}")
    verdict = "VERDICT: PASS" if report.passed_cases == report.total_cases else "VERDICT: FAIL"
    print(verdict)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Messy CSV Cleaner golden eval suite.")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=SETTINGS.golden_dataset_path,
        help="Path to golden_dataset.json",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print EvalSuiteReport as JSON instead of ASCII table.",
    )
    args = parser.parse_args()

    report = run_evaluation(args.dataset)
    if args.json:
        print(report.model_dump_json(indent=2))
    else:
        _print_table(report)
    return 0 if report.passed_cases == report.total_cases else 1


if __name__ == "__main__":
    sys.exit(main())
```

#### 3. [DEMO_SCRIPT.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/DEMO_SCRIPT.md)
```markdown
# Live Demo Script — CleanCSV (Messy CSV Cleaner)

**Target Duration:** 3 minutes (2 minutes walkthrough + 1 minute live unseen judge CSV & Twist)
**App URL:** `http://127.0.0.1:8000`

---

## 0. Pre-Flight Setup (Before Judges Arrive)

1. Open a terminal in the project root (`MESSY CSV CLEANER`) and run:
   ```powershell
   python -m uvicorn src.app:app --reload
   ```
2. Confirm `/api/health` is green by opening `http://127.0.0.1:8000` (loads instantly in `< 100 ms`).
3. Keep `USE_MOCK=true` in `.env` (default) for guaranteed zero-flake demos, OR set `USE_MOCK=false` with a valid `GEMINI_API_KEY` if you want live `gemini-4-hydrogen` calls on unseen twists.

---

## 1. Click-by-Click Live Demo Walkthrough

### Minute 0:00 – 0:45 | Home & Instant Seed Demo (`Hackathon Registrations`)
- **Action:** On the Home screen (`http://127.0.0.1:8000`), click the **`Hackathon Registrations`** preset card below the dropzone.
  - *Expected wait:* `< 20 ms` (served via `MOCK_CACHE` / deterministic engine).
- **What happens:** Transitions smoothly into **Data Preview & Analysis**.
- **Speaker Talking Point:**
  > "This is a real messy campus hackathon sheet: 2 completely blank rows, mixed dates (`24/03/2026`, `3rd Apr 2026`, `2026-04-03`, and the ambiguous `03/04/2026`), phone numbers with and without `+91`, an invalid short phone `98765`, spelling typos like `Raahul Sharma` vs `rahul sharma`, `Mohd Aman` vs `Mohammed Aman`, and a lookalike guardrail pair: `Aman Gupta` vs `Amit Gupta`."

### Minute 0:45 – 1:30 | Cleaning Analysis & Report
- **Action 1:** Click **`Clean My Data ->`** (top-right emerald button).
  - *Expected wait:* `< 20 ms` -> lands on **Cleaning Report**.
- **Point out to Judges:**
  1. **Ambiguity Warning Banner:** Shows `Row 8 · Registration Date: 03/04/2026 -> 2026-04-03 (Alternative: 2026-03-04) · Inferred column order DMY`.
  2. **Distinct-Name Guardrail:** In **Cleaned Data Preview**, `Aman Gupta` and `Amit Gupta` remain separate, while `Raahul Sharma` + `rahul sharma` merged cleanly and backfilled the missing `Team` (`ByteBuilders`).
  3. **Audit Log:** Toggle **Grouped Summary** -> **All Cell Changes** to show every `CHG-xxxx` row/column diff.

### Minute 1:30 – 2:15 | Live Sprint Twist Studio
- **Action 1:** Click **Cleaning Analysis** in the left sidebar.
  - Point out the **Data Quality Overview** donut and **Before vs. After** bar chart.
- **Action 2:** Click **`Apply Recommended Twist`** (fills: `Normalize Branch codes (CSE/CS/CompSci -> Computer Science, ECE -> Electronics) and drop rows with invalid phone numbers.`).
- **Action 3:** Click **`Apply & View Report ->`**.
  - *Expected wait:* `< 25 ms` (hash-cached / deterministic) or `1–3 s` (live Gemini 4).
- **Point out:** Row `Neha Singh` (`98765`) is dropped cleanly, `CSE` / `CompSci` / `ECE` are standardized, and every mutation is logged under `TWIST_RULE_APPLIED`.

### Minute 2:15 – 3:00 | Judge Unseen Data Live Test
- **Action 1:** Click **`Upload / Switch CSV`** in the top bar -> click **`Paste Raw CSV`**.
- **Action 2:** Paste this unseen CSV (arbitrary column headers, semicolon-free or standard comma, `03/04/2026`, missing `+91`, blank line, typo + distinct pair):

```csv
Learner,Tel_No,Joined,Track
  kiran  rao ,9876501234,03/04/2026,CSE
,,,
Kiraan Rao,+91 98765-01234,2026-04-03,CompSci
Aman Verma,09811122334,19/03/2026,ECE
Amit Verma,+919811122335,2026-03-19,IT
```

- **Action 3:** Click **`Analyze & Preview CSV`** -> go to **Cleaning Analysis**, paste this Twist rule:
  ```text
  Normalize Track codes (CSE/CompSci -> Computer Science, ECE -> Electronics, IT -> Information Technology)
  ```
- **Action 4:** Click **`Apply & View Report ->`** -> click **`Download Cleaned CSV`**.
  - *Expected outcome:* `3` clean rows (`Kiran Rao` merged, `Aman Verma` and `Amit Verma` kept separate, `03/04/2026` flagged as `2026-04-03` via `19/03/2026` DMY clue, `+91-` phone numbers unified, blank row removed).

---

## 2. Offline / API Failure Fallback Protocol

- **Default Safe Mode:** `USE_MOCK=true` in `src/config.py` / `.env`. Seed presets hit `data/mock_responses.json` (`MOCK_CACHE`), while any unseen judge CSV or custom policy automatically executes the full local 6-stage deterministic + phonetic + twist engine (`DETERMINISTIC_FALLBACK`) in `< 15 ms` with zero network dependency.
- **UI Override:** Check **`Force Mock Cache`** in **Cleaning Analysis** at any time to bypass external API calls completely.
- **Live Gemini Timeout/429 Recovery:** When `USE_MOCK=false`, `src/pipeline.py` automatically retries with `gemini-3.5-flash-lite` (`MAX_API_RETRIES=2`, `18s` timeout) and falls back cleanly to `DETERMINISTIC_FALLBACK` if unreachable—never crashing a live demo.
```

#### 4. [README.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/README.md)
Includes the one-sentence hook, verbatim Mermaid flowchart from [docs/architecture.mmd](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/architecture.mmd), architectural highlights, observed evaluation benchmark table, and 3-step quickstart.

---

### Observed Evaluation & Verification Results
- **Golden Dataset (`python -m eval.run_eval`):**
  - **Pass Rate:** `18/18 (100.00%)` — `standard: 6/6`, `edge_case: 7/7`, `adversarial: 5/5`
  - **Latency:** `p50: 3.74 ms`, `p95: 28.32 ms` (after fix; `4.83 ms` / `43.49 ms` on initial pass)
  - **Estimated Tokens (Offline Engine):** `0`
  - **Verdict:** `VERDICT: PASS`
- **Integration Checks:** Verified `EvalDatasetFile` (18 cases), verbatim Mermaid diagram in `README.md`, and FastAPI `TestClient` (`/`, `/api/health`, `/api/seeds/hackathon_registrations`, `/api/clean` with camelCase `ByteBuilders` preserved).

Your repository is complete and ready to demo (`python -m uvicorn src.app:app --reload`) or push to GitHub!

---

## Turn 13 — User  
*2026-12-01T09:42:32Z*

commit and push everything to the github and do the following:
Audit and verify every function, endpoint, and pipeline stage in this Messy CSV Cleaner repository (`src/config.py`, `src/schemas.py`, `src/pipeline.py`, `src/app.py`, `prompts/prompts.yaml`, and `data/seed_data/`).

### Verification Checklist
1. **Static & Contract Checks**
   - Verify all imports, Pydantic v2 schemas, config loaders, and `prompts/prompts.yaml` bindings load with zero errors.
   - Check that no functions are stubbed (`TODO`, `pass`, `...`, hardcoded mock outputs where real logic belongs).

2. **End-to-End Functional Tests (Run Real Code — Don't Just Read)**
   - Run the cleaning pipeline against every CSV in `data/seed_data/` in both `USE_MOCK=True` and deterministic/fallback paths.
   - Write and execute targeted tests covering all Problem #08 edge cases:
     - Mixed date formats (ISO, `DD-MM-YYYY`, `Month DD YYYY`, etc.)
     - Ambiguous dates like `03/04/2026` (column-wide disambiguation + explicit ambiguity flags in the change report)
     - Phone numbers with and without `+91`, spaces, hyphens, leading `0`, and invalid phone lengths
     - Spelling variations, inconsistent casing, and extra whitespace in names
     - Exact and normalized near-duplicate rows (confirming row preservation vs. drop logs)
     - Completely blank rows and malformed/empty CSV inputs
     - Custom live-twist rules (e.g., extra column cleanup or formatting rule)
     - Complete change report accuracy (every mutation logged with row, column, old value, new value, and reason)
   - If `src/app.py` / API endpoints exist, test every route (`GET`/`POST`, file upload, raw CSV paste, export endpoints) with FastAPI `TestClient` or live HTTP calls.

3. **Fix & Re-Verify**
   - For every broken function, failing edge case, schema mismatch, or silent bug: diagnose the root cause, apply a clean minimal fix without breaking existing contracts, and re-run all tests until 100% pass.

### Required Output Format
- **Status Table:** Each module/function/edge case (`PASS` or `FIXED` with root cause).
- **Fixes Made:** Exact files and lines changed.
- **Verification Proof:** Raw test command and final passing output.

---

## Turn 14 — User  
*2026-12-01T09:43:07Z*

now explain the wave one by one start with wave one in concise hinglish give simple flowchart to make it more understanding

### Assistant

### Wave 1 — Blueprint & Strict Contracts (Hinglish Explanation)

**Core Goal:** Actual cleaning logic likhne se pehle poore project ka **plan, architecture, data contracts aur settings** ek jagah lock karna — taaki Wave 2 (Pipeline), Wave 3 (App/UI), aur Wave 4 (Evals) bina kisi schema mismatch ya hardcoded mess ke smoothly kaam karein.

---

### Simple Flowchart — Wave 1 Kaise Connect Hota Hai

```mermaid
flowchart TD
    P["1. docs/PLAN.md (Problem, Scope Cut-Line & 60-Min Kill-Switches)"] --> A["2. docs/ARCHITECTURE.md & architecture.mmd (6-Stage Hybrid Pipeline & 3-Tier Fallback)"]
    A --> S["3. src/schemas.py (Pydantic v2 Input, AI Output & Audit Contracts)"]
    A --> C["4. src/config.py (Models, Thresholds, Env Loader & USE_MOCK Flag)"]
    S --> W2["Feeds Wave 2 (Pipeline), Wave 3 (FastAPI + UI) & Wave 4 (Evals)"]
    C --> W2
```

---

### File-by-File Breakdown (Wave 1 ki 5 Files)

1. **[PLAN.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/PLAN.md) — Game Plan & Scope Lock**
   - **Kya hai:** Problem #08 (Messy CSV Cleaner) ko 100-point rubric ke hisaab se map karta hai (40 pts unseen data, 20 pts edge cases, etc.).
   - **In-Scope vs Out-of-Scope:** Sirf core CSV cleaning + audit report + live **Twist rule** rakha hai; login, database, aur `.xlsx` explicitly cut kiye hain taaki 1 ghante mein solid tool bane.
   - **Kill-Switches:** Agar API slow ho toh `T+25m` pe `USE_MOCK=true` ya offline fallback, aur `T+50m` pe feature freeze karke unseen CSV testing.

2. **[ARCHITECTURE.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/ARCHITECTURE.md) & [architecture.mmd](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/architecture.mmd) — System Design**
   - **6-Stage Hybrid Pipeline:** Poora CSV direct LLM ko nahi bhejte (warna AI rows drop/hallucinate kar sakta hai).
     - **Stages 1–3 (Deterministic Python):** Blank rows hatana, columns auto-detect karna (`PERSON_NAME`, `PHONE`, `DATE`, `EMAIL`), `03/04/2026` jaise ambiguous dates ko column clues (`DMY` vs `MDY`) se resolve karna, aur `+91` phone numbers fix karna.
     - **Stages 4–5 (AI Layer):** Sirf tricky name spelling clusters (`Raahul` vs `Rahul`) aur judge ka **Twist rule** `gemini-4-hydrogen` ko strict JSON schema mein bhejna.
     - **Stage 6 (Deduplication + Report):** Cleaned data pe duplicates merge/remove karna (`KEEP_MOST_COMPLETE`) aur har change ka audit log banana.
   - **3-Tier Safety Net:** `MOCK_CACHE` -> `LIVE_GEMINI` (`gemini-4-hydrogen` -> `gemini-3.5-flash-lite`) -> `DETERMINISTIC_FALLBACK` (bina internet ke bhi 100% chalega).

3. **[schemas.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/schemas.py) — Strict Data Contracts (Single Source of Truth)**
   - Pydantic v2 models jo poore project ka data format enforce karte hain (`extra="forbid"`):
     - **Input:** `CleanCsvRequest` + `CleaningPolicy` (date order, phone format, `custom_twist_instruction`).
     - **AI Guardrail:** `LLMResolutionPlan` (`NameClusterResolution` + `TwistCellPatch`) — Gemini ko strictly isi JSON structure mein answer dena padta hai.
     - **Output:** `CleanCsvResponse` jisme `cleaned_csv`, har mutation ka `ChangeRecord`, `03/04/2026` jaise cases ke liye `AmbiguityWarning`, aur `CleaningSummaryMetrics` hote hain.

4. **[config.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/config.py) — Central Settings**
   - Saare constants aur `.env` settings ek hi immutable `AppConfig` mein:
     - **Models:** Primary `gemini-4-hydrogen`, fast fallback `gemini-3.5-flash-lite`, complex twist `gemini-4-argon`.
     - **Limits & Thresholds:** `NAME_SIMILARITY_THRESHOLD = 0.80`, `DEDUP_SIMILARITY_THRESHOLD = 0.90`, `API_TIMEOUT_SECONDS = 18.0`, `MAX_API_RETRIES = 2`.
     - **Demo Toggle:** `use_mock` (`USE_MOCK`) flag.

---

**Judge ko bolne ke liye 1-liner:** *"Wave 1 mein humne deterministic + AI hybrid blueprint aur Pydantic v2 contracts pehle lock kiye, taaki unseen CSV pe zero hallucination ho aur har cell change ka proof mile."*

Ready for **Wave 2** explanation? (Bolo **"next"** ya **"wave 2"**!)

---

## Turn 15 — User  
*2026-12-01T09:45:29Z*

make the a prompt for this and start doing it can you add a loading screen while the file is being uploaded

### Assistant

### Reusable Prompt

```text
Add a clean, accessible loading screen overlay in `src/static/index.html` matching our design tokens (`design-system/MASTER.md` Light & Dark modes) using GPU-only animations (`transform` and `opacity`). Show the overlay with filename, stage status, and a progress bar while a CSV file is being uploaded/read (`handleFileUpload`), fetched from seed presets (`loadSeedScenario`), or cleaned via `/api/clean` (`runCleanPipeline`), and ensure it dismisses cleanly in a `finally` block without single-frame flicker.
```

---

### What Changed in [index.html](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/static/index.html)

- **CSS (`.loading-overlay`, `.loading-card`, `.loading-spinner`, `.loading-bar-track`, `.loading-bar-fill`):** Added a centered modal overlay using existing `--bg-surface`, `--text-primary`, `--accent-primary`, `--accent-bright`, and `--border-subtle` tokens so both Light and Dark modes work automatically, animating only `transform` and `opacity` (and respecting `prefers-reduced-motion`).
- **Markup (`#loading-overlay`):** Added an accessible `role="dialog"` (`aria-modal="true"`) card with an SVG spinner, dynamic title (`#loading-title`), stage subtitle (`#loading-subtitle`), filename (`#loading-file`), and progress bar (`#loading-bar-fill`).
- **JS Wiring (`showLoading`, `updateLoading`, `hideLoading`):**
  - Added reference-counted `state.loadingDepth` + minimum `180 ms` display guard to prevent flicker across nested calls.
  - Wired into `handleFileUpload`, `loadSeedScenario`, and `runCleanPipeline` with stage progress updates and guaranteed cleanup in `finally` (plus an empty-file guard in `handleFileUpload`).

### Verification

- `node --check` on the extracted `<script>` block exited with code `0`.
- FastAPI `TestClient(app).get("/")` returned HTTP `200` and confirmed `id="loading-overlay"`, `showLoading`, `hideLoading`, and `loading-bar-fill` are present in the served HTML.

### Assistant

### Status Table

| Component / Function / Edge Case | Status | Notes / Root Cause |
|---|---|---|
| `src/config.py` (`AppConfig`, `load_settings`, `build_generation_config`) | `PASS` | Zero placeholders; Gemini 4 omits deprecated sampling keys while `gemini-3.5-flash-lite` keeps `temperature: 0.0`. |
| `src/schemas.py` (`CleanCsvRequest`, `CleanCsvResponse`, `LLMResolutionPlan`, `EvalDatasetFile`) | `PASS` | All Pydantic v2 strict contracts and `MockCacheCatalog` validate cleanly with zero placeholders. |
| `prompts/prompts.yaml` (`load_prompts`, `task_template`, `few_shot_examples`) | `PASS` | Loads cleanly and renders all 7 template placeholders (`3,377` chars rendered, 3 few-shot examples). |
| `src/pipeline.py` — `_classify_column` (Hint matching) | `FIXED` | Substring matching (`"tel" in "hostel"`) misclassified `Hostel` as `PHONE`. Replaced with whole-token/phrase `_header_matches()` + `has_non_person_hint` fallback guard. |
| `src/pipeline.py` — `_normalize_phone_cell` (`+91` + trunk `0`) | `FIXED` | `+91 09876543210` (13 digits) hit the generic international branch producing `+910-9876543210`. Added explicit `default_cc_digits + "0"` trunk-zero stripping. |
| `src/pipeline.py` — `_are_names_cluster_compatible` (`Nair` vs `Nayar`) | `FIXED` | Raw edit ratio (`0.667 < 0.72`) blocked `Sneha Nair` / `Sneha Nayar` despite matching consonant skeleton (`nr`) and phonetic ratio (`0.889`). Updated to `max(raw_ratio, phonetic_ratio) < 0.72`. |
| `data/seed_data/` (All 4 CSVs in `MOCK_CACHE` & `DETERMINISTIC_FALLBACK`) | `PASS` | All 4 presets + recommended Twist rules execute cleanly in both modes with accurate `ChangeRecord` trails. |
| Problem #08 Edge Cases (`03/04/2026`, `DMY`/`MDY`, `+91`/`+1`/invalid phones, blank/ragged rows, lookalike names, Twist) | `PASS` | All 20/20 cases in [eval/golden_dataset.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/eval/golden_dataset.json) pass after fixes. |
| `src/app.py` (`GET /`, `/api/health`, `/api/seeds`, `/api/seeds/{id}`, `POST /api/clean`, `POST /api/export/csv`) | `PASS` | Tested 200, 400 (empty CSV header), 404 (unknown seed), and 422 (empty `raw_csv`) responses via `TestClient`. |

---

### Fixes Made

1. **[src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py#L410-L470)** — Added `_header_matches()` whole-token/phrase matcher and guarded the single-value name fallback with `has_non_person_hint` (lines `410–470`).
2. **[src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py#L705-L713)** — Added country-code + trunk `0` normalization branch (`+91 09876543210` -> `+91-9876543210`).
3. **[src/pipeline.py](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/src/pipeline.py#L873-L878)** — Updated token similarity check to `max(SequenceMatcher(None, ta, tb).ratio(), SequenceMatcher(None, pa, pb).ratio()) < 0.72`.
4. **[eval/golden_dataset.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/eval/golden_dataset.json#L291-L329)** — Added regression tests `edge_08_country_code_with_trunk_zero_and_dotted_dates` and `edge_09_hostel_column_not_phone_and_nair_nayar` (total 20 cases).
5. **[data/mock_responses.json](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/data/mock_responses.json)** & **[README.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/README.md#L48-L54)** — Refreshed cached outputs (`4` scenarios, `8` hashes) and updated benchmark table to `20 / 20`.

---

### Verification Proof

**Commands run:**
1. Static AST placeholder check (`ast.Pass` / `Ellipsis` / `TODO`), `prompts/prompts.yaml` rendering, `build_generation_config`, all 4 seed datasets (`MOCK_CACHE` + `DETERMINISTIC_FALLBACK` + twists), and all FastAPI `TestClient` routes.
2. `python -m eval.run_eval`

**Observed output:**
```text
Seed hackathon_registrations: mock_rows=6, det_twist_rows=5, twist_actions=8
Seed club_attendance_sheet: mock_rows=3, det_twist_rows=3, twist_actions=7
Seed placement_drive_contacts: mock_rows=3, det_twist_rows=3, twist_actions=4
Seed hostel_mess_messy_export: mock_rows=3, det_twist_rows=3, twist_actions=2
ALL ROUTES & STATIC/SEED AUDIT CHECKS: PASS
...
Pass Rate : 20/20 (100.00%)
  - standard   : 6/6
  - edge_case  : 9/9
  - adversarial: 5/5
p50 Latency: 4.58 ms
p95 Latency: 7.73 ms
Est. Tokens: 0
VERDICT: PASS
```

---

### Git Commit & Push Status

- **Committed cleanly on `main`:** Commit `31ab9b0` (`Complete CleanCSV Waves 2-4, 60fps UI, 20-case eval suite, and audit fixes`), `11 files changed`, working tree clean (`nothing to commit`).
- **Push status (waiting on remote URL):** No Git remote (`origin`) is configured yet and `gh` CLI is not installed. Create an empty repository named `messy-csv-cleaner` at https://github.com/new and paste its HTTPS URL here (e.g. `https://github.com/<username>/messy-csv-cleaner.git`), and I will immediately run `git remote add origin <url>` and `git push -u origin main`.

---

## Turn 16 — User  
*2026-12-01T09:49:45Z*

konse github pe upload hua hai sab kuch

### Assistant

Abhi tak **kisi bhi GitHub repo pe upload (push) nahi hua hai** — `git remote -v` empty hai.

Saara code abhi sirf tumhare **local laptop** pe `main` branch mein committed hai (2 commits: `7aefe01` aur `31ab9b0`, working tree clean hai).

**GitHub pe upload karne ke liye bas 1 chota step:**
1. https://github.com/new pe jaakar ek empty repo banao (naam: `messy-csv-cleaner`, **Add a README** aur **.gitignore** unchecked rakhna).
2. Uska HTTPS link yahan paste kar do (e.g. `https://github.com/<tumhara-username>/messy-csv-cleaner.git`) — main turant `origin` add karke `git push -u origin main` chala dunga.

---

## Turn 17 — User  
*2026-12-01T09:50:34Z*

make the respository and push it

### Assistant

Installing GitHub CLI (`gh`) via `winget` so we can create the `messy-csv-cleaner` repository and push it—waiting for the installer to finish.

### Assistant

GitHub CLI (`gh` v2.106.0) is installed and your `main` branch is clean and ready to push, but `gh` is not signed in yet (`You are not logged into any GitHub hosts`).

### Next Step (1-time sign-in)
1. Open a terminal and run:
   ```powershell
   & "C:\Program Files\GitHub CLI\gh.exe" auth login
   ```
   *(Or open a new PowerShell window and run `gh auth login`, then choose **GitHub.com** → **HTTPS** → **Login with a web browser**.)*
2. Reply here once signed in (and let me know if you want the repo **public** or **private**), and I will immediately create `messy-csv-cleaner` and push `main` to GitHub.

---

## Turn 18 — User  
*2026-12-01T09:53:30Z*

i have made the repo check and push and commit everything

### Assistant

Everything is already committed cleanly on `main` (`git status` has zero uncommitted changes; latest commit `31ab9b0`).

Since `gh` is not signed in and no remote is configured yet, I can't detect the repository URL automatically. Please paste the **HTTPS URL** of the repository you just created (e.g. `https://github.com/<your-username>/messy-csv-cleaner.git`), and I will immediately run:

```powershell
git remote add origin <your-repo-url>
git push -u origin main
```

---

## Turn 19 — User  
*2026-12-01T09:55:49Z*

https://github.com/aksjc2023-code/CSV-CLEANER
this is the link push everything to it

### Assistant

Everything on `main` is now pushed to **https://github.com/aksjc2023-code/CSV-CLEANER**:

- **Remote configured:** `origin` -> `https://github.com/aksjc2023-code/CSV-CLEANER.git`
- **Branch pushed:** `main` -> `origin/main` (`7aefe01` + `31ab9b0`)

> **Note:** Your currently open file [.env.example](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.env.example) has an uncommitted local edit (`M .env.example`). If you added a real `GEMINI_API_KEY`, keep it in `.env` (which is gitignored) rather than `.env.example` before committing or pushing.

---

## Turn 20 — User  
*2026-12-01T09:58:50Z*

/good-readme improve the readme of my project , attach the following images , make the readme concise simple and professional , make the flowchart smaller keep it simple and concise 

also use the images for this

---

## Turn 21 — User  
*2026-12-01T10:00:17Z*

give the prompt for nano banana to make a professional simple concise architecture image for my project

### Assistant

Copy-paste this prompt directly into **Nano Banana** (set aspect ratio to **16:9** for slides/README):

```text
Create a clean, modern, minimalist SaaS system architecture diagram in 16:9 widescreen format for a data tool called "CleanCSV — Messy CSV Cleaner".

Visual style:
- Crisp flat vector infographic style, generous white space, razor-sharp straight orthogonal arrows, soft rounded-rectangle cards with 1px slate borders.
- Color palette: soft cool-mint background (#F4FAF7), crisp white cards (#FFFFFF), deep midnight-navy headings (#0F172A), emerald green (#059669 and #10B981) for primary pipeline flow, subtle amber (#F59E0B) for warning/fallback branch.
- Typography: clean geometric sans-serif, short 2-4 word labels inside each box, high contrast, zero clutter, zero overlapping lines.

Left-to-right flow with 4 clear columns:

Column 1 (Input):
- Card: "Messy CSV Input" (subtitle: "Upload / Paste / Seed")
- Small pill below: "Optional Twist Rule"

Column 2 (Deterministic Engine — Emerald Header):
- Box 1: "Structural Hygiene" (subtitle: "Drop Blank Rows & Index")
- Box 2: "Column Profiler" (subtitle: "Auto-Detect Types & DMY/MDY")
- Box 3: "Exact Normalizers" (subtitle: "Dates, +91 Phones, Emails")

Column 3 (AI & Guardrails — Split Path):
- Top Box: "Phonetic Blocking" (subtitle: "Name Variant Clusters")
- Middle Box (highlighted): "Gemini 4 Structured JSON" (subtitle: "Name Merges & Twist Rules")
- Bottom Amber Box (dashed fallback arrow): "3-Tier Safety Net" (subtitle: "Mock Cache & Local Fallback")
- Right Gate Box: "Pydantic v2 Guardrail" (subtitle: "Strict Schema Check")

Column 4 (Output & UI):
- Box 1: "Smart Deduplication" (subtitle: "Keep Most Complete Row")
- Box 2 (Emerald accent): "CleanCSV Output" (bullets: "Cleaned CSV", "Cell Audit Report", "03/04 Ambiguity Flags")
- Bottom Bar: "FastAPI Single-Screen Web UI"

Add a subtle top title: "CleanCSV Hybrid Architecture" and a clean 3-item legend at bottom-right ("Deterministic", "Gemini 4 AI", "Offline Fallback"). No 3D effects, no neon glow, no photorealism—pure executive slide-deck quality.
```

**Tip:** Agar text rendering mein koi minor typo aaye, toh Nano Banana ko follow-up mein bolna: *"Keep the exact layout, just fix the label text to match my prompt."*

### Assistant

Updated [README.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/README.md) using the `good-readme` structure so it is concise, scannable, and visual:

- **Added Screenshots to `docs/assets/`:**
  - [home-upload.png](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/assets/home-upload.png) (`464,164` bytes) — embedded under the intro hook.
  - [cleaning-report.jpg](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/assets/cleaning-report.jpg) (`84,587` bytes) — embedded under **What It Does**.
- **Simplified Flowchart:** Replaced the detailed vertical diagram with a compact 5-node horizontal `flowchart LR` (`CSV Upload / Paste` → `Parse & Profile Columns` → `Clean Dates, Phones & Names` → `Gemini 4 / Local Fallback` → `Deduplicate & Audit Report`), linking [docs/ARCHITECTURE.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/ARCHITECTURE.md) for the full 6-stage architecture.
- **Verified:** Checked both image assets and all 11 relative links in [README.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/README.md) resolve on disk with zero errors.

`README.md` and `docs/assets/` are ready locally whenever you want me to commit and push them to GitHub (leaving `.env.example` untouched).

---

## Turn 22 — User  
*2026-12-01T10:02:28Z*

commit and push everything to the github

### Assistant

Committed and pushed to **https://github.com/aksjc2023-code/CSV-CLEANER**:

- **Commit:** `860b475` (`Update README with screenshots and simplified architecture flowchart`)
- **Files pushed:** [README.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/README.md), [home-upload.png](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/assets/home-upload.png), and [cleaning-report.jpg](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/assets/cleaning-report.jpg) (`main -> origin/main`).
- **Skipped for safety:** [.env.example](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/.env.example) was left unstaged so any local key edits aren't pushed.

---

## Turn 23 — User  
*2026-12-01T10:04:09Z*

fully organise the files in proper structure and separate the frontend and backend

---

## Turn 24 — User  
*2026-12-01T10:06:19Z*

check the github it has pushed the files which should not be not the github fix them

### Assistant

The repository is now organized into a clean, separated **backend** and **frontend** structure:

```text
MESSY CSV CLEANER/
├── backend/
│   ├── __init__.py
│   ├── app.py              # FastAPI server + mounts /css and /js
│   ├── config.py           # Settings, model IDs, thresholds
│   ├── pipeline.py         # 6-stage hybrid cleaning & audit engine
│   └── schemas.py          # Pydantic v2 contracts
├── frontend/
│   ├── index.html          # Clean HTML markup only
│   ├── css/styles.css      # Design tokens, themes, 60fps animations
│   └── js/app.js           # UI state, API calls, charts, tables, export
├── prompts/prompts.yaml
├── data/
│   ├── mock_responses.json
│   └── seed_data/
├── eval/
│   ├── __init__.py
│   ├── golden_dataset.json
│   └── run_eval.py
├── docs/
├── design-system/
├── README.md
└── DEMO_SCRIPT.md
```

### Updated Entrypoint
Run the app with:
```powershell
python -m uvicorn backend.app:app --reload
```
And run evals with:
```powershell
python -m eval.run_eval
```

### Verification
- `node --check frontend\js\app.js` passed with exit code `0`.
- FastAPI `TestClient` verified `GET /`, `GET /css/styles.css`, `GET /js/app.js`, `GET /api/health`, `GET /api/seeds`, and `POST /api/clean` (`Backend + Frontend separation TestClient checks: PASS`).
- `python -m eval.run_eval` passed `20/20 (100.00%)` (`p50: 3.87 ms`, `p95: 6.84 ms`, `VERDICT: PASS`).

Say **"commit and push"** whenever you want me to push this new structure to GitHub (leaving `.env.example` untouched).

---

## Turn 25 — User  
*2026-12-01T10:05:07Z*

change the quality of the image in the readme to the maximum resolution and commit and push

---

## Turn 26 — User  
*2026-12-01T10:10:48Z*

convert the whole history into an md file and push it into the github

### Assistant

The conversation history is now on GitHub as [docs/CONVERSATION_HISTORY.md](file:///c:/Users/ankit/OneDrive/Desktop/MESSY%20CSV%20CLEANER/docs/CONVERSATION_HISTORY.md), pushed in commit `ea53c37` to https://github.com/aksjc2023-code/CSV-CLEANER.

- **Contents:** All 26 of your requests, each followed by my replies, with timestamps. Tool calls, raw command output and internal reasoning are left out, so it reads as a conversation and not a log dump.
- **API key redacted:** The earlier `.env.example` diff exposed a real `GEMINI_API_KEY`, and it was in the transcript. I replaced it with `[REDACTED_API_KEY]` and checked that no key pattern is left in the file. That key was visible in this chat, so you may want to rotate it.
- **Backend/frontend restructure still unpushed:** I committed only the history file. The restructure is still staged locally and has not been committed or pushed. It is not on GitHub yet.
- **Image-quality request not done:** Your earlier request to raise the README images to maximum resolution is still open. The two screenshots are only 1024×814 and 1024×575, so I can't upscale them genuinely. I can retake them at 2× with headless Chrome, or you can send higher-resolution screenshots.

Say "push the restructure" or "retake the images" to continue with either.

---

## Turn 27 — User  
*2026-12-01T10:12:09Z*

push the converstion to the github

### Assistant

The conversation file was already on GitHub from the last push. I regenerated it to include your latest messages (27 turns) and pushed it again as commit `6d53a63` on `main`: [docs/CONVERSATION_HISTORY.md](https://github.com/aksjc2023-code/CSV-CLEANER/blob/main/docs/CONVERSATION_HISTORY.md).

The API key is still redacted. The backend/frontend restructure and the higher-resolution images are still not pushed.

---

## Turn 28 — User  
*2026-12-01T10:20:13Z*

the clean data has the same student id for all the rows fix that commit and push it to the github and after that again commit and push the converstion md file

### Assistant

Now add a regression case to the eval set, then verify.

### Assistant

Fix pushed. Now regenerate and push the conversation file.
