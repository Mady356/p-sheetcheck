# Final Two Weeks Plan

## Final project target

By the final presentation, p-SheetCheck should be a small but complete static-analysis system for financial spreadsheets.

A user should be able to give the system an Excel workbook and receive a list of suspicious cells with an explanation of why they were flagged. The project should also include a reproducible benchmark of known spreadsheet errors and an evaluation showing which error types the detector can and cannot catch.

The goal is not to detect every possible Excel mistake. The goal is to make one technically coherent system, evaluate it honestly, and be able to explain the research contribution.

## Current state

Already present or partially complete:
- Formula normalization exists on main and has tests.
- A spreadsheet error taxonomy exists on main.
- A dependency graph implementation exists on the `aneesh-dependency-graph` branch.
- Benchmark files and synthetic corrupted workbooks exist on the `week2/andrei-formula-research` branch.

Still missing or incomplete:
- No shared workbook/formula extraction module on main.
- Dependency graph work is not merged and does not yet have automated tests.
- The synthetic benchmark branch does not include the mutation implementation described in its research note.
- The benchmark CSV and taxonomy use inconsistent error names/schema.
- Some CSV rows refer to corrupted workbook filenames that are not actually committed.
- No baseline detector exists.
- No evaluation harness exists.
- No end-to-end command exists for analyzing a workbook.
- There are no final experimental results.

## Universal preparation for everyone

Before starting, everyone should read:
1. `README.md`
2. `research/error_taxonomy.md`
3. `src/normalize.py` and `tests/test_normalize.py`
4. The Week 2 work relevant to dependency graphs and benchmark generation once those branches are merged.

Everyone should understand this final pipeline:

```
.xlsx workbook
    |
    v
formula extraction
    |
    v
formula normalization
    |
    +------------------+
    |                  |
    v                  v
structural patterns   dependency graph
    |                  |
    +--------+---------+
             |
             v
       anomaly detector
             |
             v
    suspicious cells + reason
             |
             v
 benchmark evaluation
```

---

# Week 1 — Complete and integrate the technical system

## Andre — Workbook extraction layer

Goal: create the shared input layer used by every detector.

Tasks:
- Implement `src/extract.py`.
- Load an `.xlsx` workbook with formulas preserved.
- Return formula cells with sheet, coordinate, formula, row, and column information.
- Support multiple worksheets.
- Add tests for formula extraction.
- Add at least one clean workbook fixture.

Deliverables:
- `src/extract.py`
- `tests/test_extract.py`
- clean example workbook

Acceptance:
- Other modules can call one function to get all formula cells from a workbook.

## Ria — Benchmark and taxonomy cleanup

Goal: make the benchmark definitions consistent enough that evaluation results are trustworthy.

Tasks:
- Review the current nine-category taxonomy.
- Choose the five to seven categories that we can realistically generate and evaluate in two weeks.
- Fix incorrect or inconsistent examples.
- Define one canonical error name for every category.
- Finalize one benchmark CSV schema and document every column.
- Manually review a sample of generated errors to make sure they are genuinely plausible spreadsheet mistakes.

Deliverables:
- revised `research/error_taxonomy.md`
- revised `benchmark/errors_template.csv`
- `research/benchmark_protocol.md`

Acceptance:
- Mutation and evaluation code use exactly the same category names and CSV fields.

## Maadhavan — Structural detector and integration lead

Goal: turn formula normalization into the first real p-SheetCheck detector.

Tasks:
- Review and harden `normalize_formula` against the benchmark formulas.
- Implement a structural detector that groups comparable formulas in rows/columns and identifies cells whose normalized formula pattern differs from the dominant pattern.
- Return a structured finding containing cell, anomaly type, expected pattern, observed pattern, and a simple score.
- Coordinate interfaces between extraction, normalization, graph, mutation, and evaluation modules.
- Add tests for structural anomalies.

Deliverables:
- `src/structural_detector.py`
- additional normalization tests if needed
- `tests/test_structural_detector.py`

Acceptance:
- Given a small workbook with one deliberately broken repeated formula, the detector identifies the correct cell.

## Aneesh — Merge and strengthen dependency graph analysis

Goal: make dependency structure a second source of evidence rather than a disconnected prototype.

Tasks:
- Update the dependency-graph branch against current main and open/merge a PR.
- Add automated tests for graph nodes and edge direction.
- Expose reusable functions for cell predecessors/successors and dependency signatures.
- Implement at least one graph-based anomaly feature, such as a formula cell whose dependency offsets differ from neighboring cells with otherwise similar roles.
- Document unsupported references.

Deliverables:
- `src/dependency_graph.py` on main
- `tests/test_dependency_graph.py`
- reusable dependency-signature function

Acceptance:
- The graph can be built from the same workbook used by the structural detector and can identify at least one intentionally abnormal dependency pattern.

## Andrei — Reproducible mutation engine and benchmark corpus

Goal: convert the existing benchmark artifacts into reproducible code.

Tasks:
- Commit the missing mutation implementation.
- Align mutation error names and CSV fields with Ria's final schema.
- Ensure every CSV row points to a workbook that actually exists.
- Generate mutations deterministically from a random seed.
- Support at least five error categories.
- Create at least 50 total injected errors across several generated workbook copies.
- Add tests proving that clean workbooks are not overwritten and that mutations are reproducible.

Deliverables:
- `src/mutate.py`
- `tests/test_mutate.py`
- `benchmark/errors.csv`
- clean/corrupted workbook fixtures

Acceptance:
- One command/function can regenerate the benchmark from clean workbooks and a seed.

## Federico — Baseline detector and evaluation harness

Goal: create the experimental framework that tells us whether the project works.

Tasks:
- Implement a deliberately simple baseline detector, such as raw formula-pattern comparison without normalization.
- Implement benchmark loading.
- Match predicted suspicious cells against ground truth.
- Compute TP, FP, FN, precision, recall, and F1.
- Report metrics overall and by error category.
- Make the evaluation code reusable for multiple detectors.

Deliverables:
- `src/baseline.py`
- `src/evaluate.py`
- `tests/test_evaluate.py`
- initial `research/baseline_results.md`

Acceptance:
- We can run the baseline against the benchmark and get reproducible numeric results.

---

# Week 2 — Run experiments, integrate, and prepare the final demonstration

## Andre — End-to-end command-line interface

Tasks:
- Build a simple command such as:
  `python -m src.cli examples/clean/model.xlsx`
- Run extraction and available detectors.
- Print suspicious cells with short explanations.
- Add optional CSV or JSON output.
- Improve error handling for invalid files.

Final deliverable:
- `src/cli.py`
- README demo instructions

## Ria — Manual validation and research write-up

Tasks:
- Manually inspect a sample of true positives, false positives, and false negatives.
- Explain which error categories are easiest and hardest to detect and why.
- Write the problem statement, benchmark methodology, limitations, and real-world relevance.
- Check that the final presentation does not overclaim what the system can do.

Final deliverables:
- `research/final_analysis.md`
- manually reviewed examples for the presentation

## Maadhavan — Final detector integration and technical narrative

Tasks:
- Integrate structural and graph-based findings into one analysis result format.
- Decide whether graph evidence improves ranking or should be reported as a separate method.
- Fix integration bugs and ensure all modules use consistent data structures.
- Run the full test suite before the final demo.
- Write the architecture/algorithm section of the final technical summary.

Final deliverables:
- integrated analysis pipeline
- final architecture documentation
- final demo workflow

## Aneesh — Graph experiment and ablation

Tasks:
- Evaluate the graph-based method on the benchmark.
- Compare:
  1. simple baseline
  2. normalized structural detector
  3. structural + dependency-graph information
- Identify which error types actually benefit from dependency information.
- Simplify or remove graph features that do not provide useful signal.

Final deliverable:
- `research/graph_results.md`
- metrics ready for the final results table

## Andrei — Final benchmark quality and reproducibility

Tasks:
- Regenerate the final benchmark cleanly from source workbooks.
- Verify every corrupted cell against ground truth.
- Ensure category counts are reasonably balanced.
- Record seeds/configuration so the benchmark can be regenerated.
- Add a short benchmark README describing how the corpus was created.

Final deliverables:
- final benchmark corpus
- `benchmark/README.md`
- reproducibility instructions

## Federico — Final experiments and results

Tasks:
- Run all detectors against the same final benchmark.
- Produce the final overall and per-category metrics table.
- Record runtime if practical.
- Check results for obvious evaluation bugs.
- Write a short results summary describing what improved over the baseline.

Final deliverables:
- `research/final_results.md`
- final metrics table for the presentation

---

# Definition of done

The project is complete when:

- `main` contains all required modules.
- All core tests pass.
- A workbook can be analyzed from one command.
- The benchmark contains at least 50 reproducible injected errors across at least five error categories.
- We have at least a simple baseline and a normalized structural detector.
- Dependency-graph analysis is either evaluated as a second method or incorporated into the detector.
- Precision, recall, and F1 are reported overall and by category.
- The README explains setup, architecture, demo usage, benchmark generation, and results.
- The final presentation includes one clean example where the system catches an Excel-valid but logically suspicious formula.

## Scope rule

Do not spend these two weeks building a web app, adding an LLM, or trying to support every Excel feature. Depth, reproducibility, and evaluation are more valuable for this project than extra product features.
