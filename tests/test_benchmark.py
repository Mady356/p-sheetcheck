"""The committed benchmark rows must match the committed workbooks."""

import csv
from pathlib import Path

from openpyxl import load_workbook

from src.models import ERROR_TYPES, canonical_error_type

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "benchmark" / "errors.csv"
HEADER = (
    "workbook,sheet,cell,correct_formula,corrupted_formula,"
    "error_type,seed,clean_workbook"
)


def _cells(path):
    workbook = load_workbook(path, data_only=False)
    values = {}
    for sheet in workbook.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    values[(sheet.title, cell.coordinate)] = str(cell.value)
    workbook.close()
    return values


def test_template_uses_the_canonical_header():
    template = (ROOT / "benchmark" / "errors_template.csv").read_text().strip()
    assert template == HEADER


def test_every_row_matches_a_real_changed_cell():
    with CSV_PATH.open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 10
    clean_path = ROOT / "examples" / "clean" / "sales.xlsx"
    corrupted_path = ROOT / "examples" / "corrupted" / "sales_seed42.xlsx"
    clean = _cells(clean_path)
    corrupted = _cells(corrupted_path)
    recorded = set()

    for row in rows:
        assert (ROOT / row["workbook"]).is_file()
        assert (ROOT / row["clean_workbook"]).is_file()
        assert row["workbook"] == "examples/corrupted/sales_seed42.xlsx"
        assert row["clean_workbook"] == "examples/clean/sales.xlsx"
        assert row["seed"] == "42"
        assert canonical_error_type(row["error_type"]) in ERROR_TYPES
        key = (row["sheet"], row["cell"])
        assert clean[key] == row["correct_formula"]
        assert corrupted[key] == row["corrupted_formula"]
        assert clean[key] != corrupted[key]
        recorded.add(key)

    changed = {key for key in clean if clean[key] != corrupted.get(key)}
    assert changed == recorded
