"""Benchmark scoring.

shortcut: matching is unimplemented, Federico owns it in week 1.
Count-to-rate conversion already lives in ``src.models.score_counts``.

A finding matches a ground-truth row when ``workbook``, ``sheet``, and
``cell`` are equal. One ground-truth row is one true positive even if
several findings name it. A finding that matches nothing is a false
positive. A ground-truth row with no finding is a false negative.
Per-type rates use the same rules on rows of that error type. Unmatched
findings stay in the overall false-positive count only.
"""

from __future__ import annotations

from src.models import BenchmarkRecord, EvaluationResult, Finding


def evaluate(
    findings: list[Finding], records: list[BenchmarkRecord]
) -> EvaluationResult:
    """Match findings to ground truth and score them."""
    raise NotImplementedError("evaluation harness is Federico's week 1 deliverable")
