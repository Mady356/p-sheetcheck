"""Normalized structural anomaly detector.

shortcut: signature only, Maadhavan implements the detector in week 1.
"""

from __future__ import annotations

from src.models import Finding, FormulaCell


def detect(formulas: list[FormulaCell]) -> list[Finding]:
    """Flag formula cells whose normalized pattern differs from their neighbors.

    Group comparable formulas along a row or a column. Set ``detector`` to
    ``"structural"``. Set ``workbook`` from ``FormulaCell.path``.
    """
    raise NotImplementedError(
        "structural detector is Maadhavan's week 1 deliverable"
    )
