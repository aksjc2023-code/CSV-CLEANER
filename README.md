# CleanCSV — Messy CSV Cleaner

CleanCSV turns messy student, attendance, and registration CSVs—with mixed or ambiguous dates (`03/04/2026`), inconsistent `+91` phone numbers, name typos, blank rows, and duplicates—into verified CSVs with a cell-by-cell audit report.

![CleanCSV Home & Upload Dropzone](docs/assets/home-upload.png)

## What It Does

- **Dates & Ambiguity Flags:** Standardizes mixed dates to ISO-8601 (`YYYY-MM-DD`), infers `DMY` vs `MDY` from column clues, and flags dual-valid dates like `03/04/2026` in an explicit warning banner.
- **Phone Normalization:** Converts `+91`, `0091`, leading `0`, spaced, and bare 10-digit numbers to `+91-XXXXXXXXXX` while preserving international codes and flagging invalid lengths.
- **Name & Duplicate Cleanup:** Merges spelling variations (`Raahul` → `Rahul`, `Mohd` → `Mohammed`, `Nair` → `Nayar`), keeps distinct lookalike names separate (`Aman` vs `Amit`), drops blank rows, and backfills missing cells across duplicates.
- **Live Twist Rules:** Applies optional natural-language rules (e.g., expanding `CSE`/`CompSci` or dropping invalid-phone rows) via Gemini 4 with deterministic offline fallback.
- **Full Audit Report:** Logs every mutation (`row`, `column`, `before`, `after`, `reason`) and exports both the cleaned CSV and JSON report in one click.

![CleanCSV Cleaning Report & Diff](docs/assets/cleaning-report.jpg)

## How It Works

```mermaid
flowchart LR
    A["CSV Upload / Paste"] --> B["Parse & Profile Columns"]
    B --> C["Clean Dates, Phones & Names"]
    C --> D["Gemini 4 / Local Fallback"]
    D --> E["Deduplicate & Audit Report"]
```

For the full 6-stage pipeline and model routing details, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Quickstart

```powershell
pip install -r requirements.txt
copy .env.example .env
python -m uvicorn backend.app:app --reload
```

Open **http://127.0.0.1:8000** in your browser. (`USE_MOCK=true` works offline out of the box; set `USE_MOCK=false` and add `GEMINI_API_KEY` in `.env` for live Gemini 4 calls.)

## Benchmark

Verified via `python -m eval.run_eval` (`DETERMINISTIC_FALLBACK`, zero mock shortcuts):

| Check | Result |
|---|---|
| **Golden Eval Suite** | **20 / 20 (100.00%)** (`6` standard, `9` edge, `5` adversarial) |
| **p50 Latency** | `4.58 ms` |
| **p95 Latency** | `7.73 ms` |
| **Offline Tokens** | `0` |

## Project Structure

- [backend/app.py](backend/app.py) — FastAPI API server and static frontend mount
- [backend/pipeline.py](backend/pipeline.py) — 6-stage hybrid cleaning and audit engine
- [backend/schemas.py](backend/schemas.py) & [backend/config.py](backend/config.py) — Pydantic v2 contracts and settings
- [frontend/index.html](frontend/index.html), [frontend/css/styles.css](frontend/css/styles.css), [frontend/js/app.js](frontend/js/app.js) — Separated HTML, CSS, and JS UI
- [prompts/prompts.yaml](prompts/prompts.yaml) — Versioned Gemini system prompt and few-shot examples
- [docs/PLAN.md](docs/PLAN.md) & [DEMO_SCRIPT.md](DEMO_SCRIPT.md) — Scope plan and 3-minute live demo guide
