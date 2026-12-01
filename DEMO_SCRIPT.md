# Live Demo Script — CleanCSV (Messy CSV Cleaner)

**Target Duration:** 3 minutes (2 minutes walkthrough + 1 minute live unseen judge CSV & Twist)
**App URL:** `http://127.0.0.1:8000`

---

## 0. Pre-Flight Setup (Before Judges Arrive)

1. Open a terminal in the project root (`MESSY CSV CLEANER`) and run:
   ```powershell
   python -m uvicorn backend.app:app --reload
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

- **Default Safe Mode:** `USE_MOCK=true` in `backend/config.py` / `.env`. Seed presets hit `data/mock_responses.json` (`MOCK_CACHE`), while any unseen judge CSV or custom policy automatically executes the full local 6-stage deterministic + phonetic + twist engine (`DETERMINISTIC_FALLBACK`) in `< 15 ms` with zero network dependency.
- **UI Override:** Check **`Force Mock Cache`** in **Cleaning Analysis** at any time to bypass external API calls completely.
- **Live Gemini Timeout/429 Recovery:** When `USE_MOCK=false`, `backend/pipeline.py` automatically retries with `gemini-3.5-flash-lite` (`MAX_API_RETRIES=2`, `18s` timeout) and falls back cleanly to `DETERMINISTIC_FALLBACK` if unreachable—never crashing a live demo.
