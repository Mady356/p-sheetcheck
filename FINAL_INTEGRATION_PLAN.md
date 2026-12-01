# Final integration plan

This is the merge order for the last two weeks. Assignment details are in `FINAL_TWO_WEEKS.md`. Shared types are in `src/models.py`. Benchmark columns are in `benchmark/SCHEMA.md`.

## 1. Dependency order

Two tracks can move at the same time, then they meet at evaluation.

```
extraction (Andre)
    -> normalization (already on main)
        -> structural detector (Maadhavan)

clean workbook
    -> mutation engine (Andrei)
        -> benchmark ground truth

formula references
    -> dependency graph (integrated)
        -> graph feature (Aneesh)

baseline (Federico) + structural detector + graph feature
    -> evaluation (Federico)
        -> CLI and demo (Andre) + results (Federico, Aneesh, Ria)
```

Week 1 can start in parallel. Week 2 experiments wait until one benchmark file is frozen.

## 2. Interfaces that stay put

Do not change these without agreement from Maadhavan, the integration lead:

- `src/models.py`: `FormulaCell`, `Finding`, `BenchmarkRecord`, `EvaluationResult`, `score_counts`, and `ERROR_TYPES`.
- Function names: `extract_formulas`, `structural_detector.detect`, `baseline.detect`, `mutate.generate`, `evaluate.evaluate`, `build_dependency_graph`.
- The match rule in `src/evaluate.py`: a hit is the same `workbook`, `sheet`, and `cell`.
- `benchmark/SCHEMA.md` column names and error-type strings.

A detector sets `Finding.detector` to `baseline`, `structural`, or `graph`. `Finding.workbook` is the corrupted workbook path, the same string as the CSV `workbook` column.

## 3. Branch names

Branch from current `main`:

- `week1/andre-extract`
- `week1/ria-benchmark`
- `week1/maadhavan-structural`
- `week1/aneesh-graph`
- `week1/andrei-mutate`
- `week1/federico-eval`

Week 2 uses the same pattern with `week2/`. One assignment per branch. Do not keep working on `aneesh-dependency-graph` or `week2/andrei-formula-research`; their useful files are already integrated.

## 4. Pull requests

Open a pull request into `main`. In the body, say what changed, how it was tested, and what is still missing. Include tests for new behavior. Do not edit another person's owned files unless the change is required to make the tests pass. Do not report precision, recall, or F1 from a run that is not produced by the committed code.

## 5. When Week 1 merges

Merge each Week 1 pull request as soon as its acceptance criteria pass. Do not wait for the whole team. The intended order when two pull requests touch the same area is: extraction, then detectors that call it, then evaluation. The mutation engine can merge whenever its tests pass.

## 6. Week 2 uses one frozen benchmark

Andrei regenerates the corpus and tags it in the pull request, for example by recording the seed in `benchmark/README.md`. After that pull request merges, detectors and write-ups use that `benchmark/errors.csv` only. A later corpus change needs a new pull request and invalidates unpublished numbers. The current ten-row file is a repaired sample, not the frozen final benchmark.

## 7. Definition of done

The project is done when `main` can do all of the following:

- `python -m src.cli workbook.xlsx` prints suspicious cells and a short reason for each.
- The benchmark has at least 50 injected errors, regenerated from a recorded seed, across at least five of the canonical error types.
- The same benchmark is scored for a raw-formula baseline, the normalized structural detector, and a graph method or graph feature.
- The results report precision, recall, and F1 overall and by error type, plus a short look at false positives and false negatives.
- The numbers answer two questions: does normalized structural analysis beat the baseline, and does dependency information help any error type?
- The README explains setup, the demo command, how to regenerate the benchmark, and where the results are.

No web app, model API, database, or authentication. No invented metrics.
