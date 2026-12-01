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

from backend.config import SETTINGS, build_generation_config
from backend.schemas import (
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


def _header_matches(header_lower: str, hints: tuple[str, ...]) -> bool:
    """Match header hint keywords on whole token or phrase boundaries."""
    word_list = re.findall(r"[a-z0-9]+", header_lower)
    tokens = set(word_list)
    normalized_phrase = " ".join(word_list)
    for hint in hints:
        hint_parts = re.findall(r"[a-z0-9]+", hint.lower())
        if len(hint_parts) == 1:
            if hint_parts[0] in tokens:
                return True
        elif " ".join(hint_parts) in normalized_phrase:
            return True
    return False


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

    has_email_hint = _header_matches(h_lower, EMAIL_HEADER_HINTS)
    has_phone_hint = _header_matches(h_lower, PHONE_HEADER_HINTS)
    has_date_hint = _header_matches(h_lower, DATE_HEADER_HINTS)
    has_id_hint = _header_matches(h_lower, ID_HEADER_HINTS)
    has_non_person_hint = _header_matches(h_lower, NON_PERSON_NAME_HINTS)
    has_person_hint = (not has_non_person_hint) and (not has_id_hint) and _header_matches(
        h_lower, PERSON_NAME_HEADER_HINTS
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
        if has_non_person_hint or (unique_ratio <= 0.65 and avg_words <= 3.0):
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
    elif len(digits) == len(default_cc_digits) + 11 and digits.startswith(default_cc_digits + "0"):
        national = digits[len(default_cc_digits) + 1:]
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
        if max(SequenceMatcher(None, ta, tb).ratio(), SequenceMatcher(None, pa, pb).ratio()) < 0.72:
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
