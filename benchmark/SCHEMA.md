# Benchmark schema

This is the only ground-truth format detectors and the evaluator should read.

## Error types

Use these names exactly:

| Name | Meaning |
|---|---|
| `wrong_reference` | A valid cell reference points at the wrong cell. |
| `wrong_operator` | An operator is swapped, such as `+` for `*`. |
| `hardcoded_value` | A formula is replaced by a constant, or a constant is folded in. |
| `wrong_period` | The row is right and the period column is wrong. |
| `missing_term` | A term is missing from a sum or other composite formula. |
| `wrong_range` | An aggregate covers too few or too many cells. |
| `anchoring_error` | A `$` anchor is missing or misplaced. |
| `wrong_function` | A plausible function is substituted, such as `AVERAGE` for `SUM`. |

`wrong_cell_reference` is an old alias of `wrong_reference`. `unit_scale_error` is described in `research/error_taxonomy.md` and is not in this set.

## CSV columns

`benchmark/errors.csv` and `benchmark/errors_template.csv` use this header:

```
workbook,sheet,cell,correct_formula,corrupted_formula,error_type,seed,clean_workbook
```

| Column | Required | Meaning |
|---|---|---|
| `workbook` | yes | Path of the corrupted workbook, relative to the repo root. |
| `sheet` | yes | Worksheet name. |
| `cell` | yes | A1 coordinate of the injected error. |
| `correct_formula` | yes | Formula in the clean workbook. |
| `corrupted_formula` | yes | Value in the corrupted workbook. A constant has no leading `=`. |
| `error_type` | yes | One of the names above. |
| `seed` | yes | Seed that produced the row. Empty only if the row was written by hand. |
| `clean_workbook` | yes | Path of the clean workbook the mutation was made from. |

A row counts only if both files exist, the clean cell equals `correct_formula`, the corrupted cell equals `corrupted_formula`, and those two values differ.

## Deprecated columns

The earlier template header added `error_id`, `correct_value`, `corrupted_value`, `value_changes`, `injection_method`, and `notes`. Those columns are not part of this contract. Calculated values were never filled in, and this repository does not invent them.

## Current corpus

`benchmark/errors.csv` has ten checked rows for seed 42. The clean file is `examples/clean/sales.xlsx`. The corrupted file is `examples/corrupted/sales_seed42.xlsx`. Rows that pointed at `sales_seed43.xlsx` were removed because that file was never committed. This is a repaired sample, not the final 50-error benchmark.
