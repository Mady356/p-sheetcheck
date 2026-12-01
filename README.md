# p-SheetCheck

p-SheetCheck is a research project exploring whether spreadsheet formulas can be analyzed like programs to detect semantic errors that Excel itself does not flag.

## Core pipeline

Excel workbook -> formula extraction -> formula representation -> dependency graph -> anomaly detection -> benchmark/evaluation

## Week 2 goal

By the end of Week 2, the team should have the first pieces of an end-to-end pipeline:

1. Load `.xlsx` workbooks and extract formula cells.
2. Represent formulas in a form that can be compared across cells.
3. Build a directed cell-dependency graph.
4. Create a small benchmark of intentionally corrupted spreadsheet formulas.
5. Implement at least one simple anomaly-detection baseline.
6. Run the baseline against the benchmark and report basic results.

See `WEEK_2_ASSIGNMENTS.md` for shared readings and individual responsibilities.

## Repository structure

- `src/` - implementation
- `examples/clean/` - correct example spreadsheets
- `examples/corrupted/` - versions with intentional errors
- `benchmark/` - ground-truth error records and evaluation data
- `tests/` - automated tests
- `research/` - notes, findings, and design decisions

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```

`python -m pytest` from the repository root runs the tests.

## What runs today

`src/normalize.py` rewrites A1 formulas relative to the cell that contains them. `src/dependency_graph.py` builds a directed graph of formula references. `benchmark/errors.csv` records ten checked errors in the sales workbook. Shared record types are in `src/models.py`. Extraction, detectors, mutation, evaluation, and `python -m src.cli` are interfaces with no detection logic yet.

The next two weeks are specified in `FINAL_TWO_WEEKS.md`. How the pieces merge is `FINAL_INTEGRATION_PLAN.md`. The benchmark columns are `benchmark/SCHEMA.md`.

## Working agreement

Each person owns one task. Keep changes small, document assumptions, and use a separate branch before opening a pull request.
