"""Workbook extraction interface.

shortcut: signature only, Andre implements loading in week 1.
"""

from __future__ import annotations

from src.models import FormulaCell


def extract_formulas(path: str) -> list[FormulaCell]:
    """Return every formula cell in an ``.xlsx`` workbook.

    Load with ``data_only=False`` so ``formula`` is the formula text.
    ``path`` is the workbook path. Include the sheet name, A1 coordinate,
    1-based row, and 1-based column. Read every worksheet.
    """
    raise NotImplementedError("extract_formulas is Andre's week 1 deliverable")
