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
