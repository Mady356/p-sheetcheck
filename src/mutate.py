"""Synthetic spreadsheet mutation.

shortcut: signature only, Andrei implements generation in week 1.
Do not modify the clean workbook.
"""

from __future__ import annotations

from src.models import BenchmarkRecord


def generate(clean_path: str, output_dir: str, seed: int) -> list[BenchmarkRecord]:
    """Write corrupted copies of ``clean_path`` and return ground-truth rows.

    Use ``canonical_error_type`` for ``error_type``. Set ``workbook`` to the
    corrupted file and ``clean_workbook`` to ``clean_path``. Same seed and
    clean workbook must produce the same files and rows.
    """
    raise NotImplementedError("mutation engine is Andrei's week 1 deliverable")
