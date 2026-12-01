"""Simple formula-pattern baseline.

shortcut: signature only, Federico implements the baseline in week 1.
"""

from __future__ import annotations

from src.models import Finding, FormulaCell


def detect(formulas: list[FormulaCell]) -> list[Finding]:
    """Flag formula cells using raw formula text, without normalization.

    Set ``detector`` to ``"baseline"``. Set ``workbook`` from ``FormulaCell.path``.
    """
    raise NotImplementedError("baseline detector is Federico's week 1 deliverable")
