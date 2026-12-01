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
