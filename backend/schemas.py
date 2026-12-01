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
