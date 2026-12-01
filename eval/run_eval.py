"""Automated golden-dataset evaluation runner for Messy CSV Cleaner."""

from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

from backend.config import SETTINGS
from backend.pipeline import clean_csv
from backend.schemas import EvalCaseResult, EvalDatasetFile, EvalSuiteReport, EvalTestCase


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
