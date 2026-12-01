"""Shared records for extraction, detection, benchmarks, and scoring.

Detectors and the evaluator should import these types instead of inventing
their own dictionaries. Column names for the CSV live in ``benchmark/SCHEMA.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

# Categories the two-week experiment can score. ``unit_scale_error`` remains
# in the taxonomy note and is not part of this set.
ERROR_TYPES = (
    "wrong_reference",
    "wrong_operator",
    "hardcoded_value",
    "wrong_period",
    "missing_term",
    "wrong_range",
    "anchoring_error",
    "wrong_function",
)

ERROR_TYPE_ALIASES = {
    "wrong_cell_reference": "wrong_reference",
}


def canonical_error_type(name: str) -> str:
    """Return the canonical error type, or raise ``ValueError``."""
    canonical = ERROR_TYPE_ALIASES.get(name, name)
    if canonical not in ERROR_TYPES:
        raise ValueError(f"unknown error type: {name}")
    return canonical


@dataclass(frozen=True)
class FormulaCell:
    """One formula cell loaded from a workbook."""

    path: str
    sheet: str
    coordinate: str
    formula: str
    row: int
    column: int


@dataclass(frozen=True)
class Finding:
    """One suspicious cell reported by a detector.

    ``workbook`` must be the same path string stored in the benchmark CSV
    ``workbook`` column, which is the corrupted file under test.
    """

    workbook: str
    sheet: str
    cell: str
    detector: str
    anomaly_type: str
    observed_pattern: str
    expected_pattern: str | None = None
    score: float | None = None
    explanation: str = ""


@dataclass(frozen=True)
class BenchmarkRecord:
    """One injected error. ``workbook`` is the corrupted file."""

    workbook: str
    sheet: str
    cell: str
    correct_formula: str
    corrupted_formula: str
    error_type: str
    seed: str = ""
    clean_workbook: str = ""


@dataclass(frozen=True)
class EvaluationResult:
    """Counts and rates for one detector on one benchmark slice.

    ``tp``, ``fp``, and ``fn`` are true positives, false positives, and
    false negatives. Rates are 0.0 when the denominator is 0.
    ``by_error_type`` uses the same shape per canonical error type.
    Unmatched findings have no error type, so they stay in the overall
    false-positive count and are omitted from the per-type counts.
    """

    tp: int
    fp: int
    fn: int
    precision: float
    recall: float
    f1: float
    by_error_type: dict[str, EvaluationResult] | None = None


def score_counts(
    tp: int,
    fp: int,
    fn: int,
    *,
    by_error_type: dict[str, EvaluationResult] | None = None,
) -> EvaluationResult:
    """Turn match counts into precision, recall, and F1."""
    if min(tp, fp, fn) < 0:
        raise ValueError("counts cannot be negative")
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall)
        else 0.0
    )
    return EvaluationResult(tp, fp, fn, precision, recall, f1, by_error_type)
