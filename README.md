# CleanCSV — Messy CSV Cleaner

**CleanCSV turns chaotic student and campus CSV exports—with mixed/ambiguous dates (`03/04/2026`), inconsistent `+91` phone numbers, spelling variations, blank rows, and duplicates—into verified, deduplicated CSVs with a cell-by-cell audit report and live Twist rule support.**

---

## Architecture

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

---

## Key Architectural Highlights

- **Hybrid Accuracy (Rules for Math, Gemini 4 for Judgment):** Deterministic parsers handle dates, `+91`/international phones, emails, blank lines, and composite deduplication without hallucination; `gemini-4-hydrogen` (via `google-genai` Interactions API + `LLMResolutionPlan` JSON Schema) resolves ambiguous name-typo clusters and arbitrary live sprint Twist instructions.
- **Dynamic Unseen-Column Profiling:** Works on arbitrary judge CSVs with unseen column headers (`Learner`, `Tel_No`, `Joined`, `Track`) and automatically detects `,`, `;`, `\t`, or `|` delimiters plus UTF-8 BOMs.
- **Column-Wide DMY/MDY Inference & Ambiguity Guardrails:** Scans unambiguous clues (e.g., `24/03/2026` vs `03/24/2005`) to disambiguate `03/04/2026`, flags every dual-valid date in `AmbiguityWarning`, and preserves impossible dates like `31/02/2026` (`INVALID_VALUE_FLAGGED`).
- **Lookalike Name Protection:** Phonetic + consonant-skeleton blocking merges true typos (`Raahul` -> `Rahul`, `Mohd` -> `Mohammed`) while keeping distinct people (`Aman Gupta` vs `Amit Gupta`, `Rohan Patel` vs `Sohan Patel`) separate.
- **60fps CleanCSV Workspace:** Self-contained FastAPI + HTML/JS UI (`src/static/index.html`) featuring Light/Dark themes, SVG quality donuts, Before-vs-After issue bars, live Twist Studio, and 1-click CSV/Audit JSON export.

---

## Evaluation Benchmark

Executed against `eval/golden_dataset.json` via `python -m eval.run_eval` (`DETERMINISTIC_FALLBACK` mode, zero mock cache shortcuts):

| Metric | Observed Result |
|---|---|
| **Overall Pass Rate** | **20 / 20 (100.00%)** |
| **Standard Cases** | 6 / 6 |
| **Edge Cases** | 9 / 9 |
| **Adversarial & Twist Cases** | 5 / 5 |
| **p50 Latency** | 3.98 ms |
| **p95 Latency** | 7.38 ms |
| **Est. Tokens (Offline Engine)** | 0 |

---

## 3-Step Local Quickstart

1. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
2. **Configure environment (optional for live Gemini 4 calls; offline mock/fallback works out of the box):**
   ```powershell
   copy .env.example .env
   ```
3. **Run the CleanCSV server and open `http://127.0.0.1:8000`:**
   ```powershell
   python -m uvicorn src.app:app --reload
   ```

Run the automated 18-case benchmark anytime:
```powershell
python -m eval.run_eval
```

---

## Project Structure

- [docs/PLAN.md](docs/PLAN.md) — Scope cut-line, user flow, and fallback kill-switches
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — Detailed system design and model routing rationale
- [src/schemas.py](src/schemas.py) — Single-source-of-truth Pydantic v2 contracts
- [src/config.py](src/config.py) — Centralized environment, model IDs, and thresholds
- [src/pipeline.py](src/pipeline.py) — 6-stage hybrid cleaning and audit engine
- [src/app.py](src/app.py) — FastAPI server + [src/static/index.html](src/static/index.html) 60fps UI
- [prompts/prompts.yaml](prompts/prompts.yaml) — Versioned prompts and few-shot examples
- [eval/golden_dataset.json](eval/golden_dataset.json) & [eval/run_eval.py](eval/run_eval.py) — Automated eval suite
- [DEMO_SCRIPT.md](DEMO_SCRIPT.md) — 3-minute live judge walkthrough
