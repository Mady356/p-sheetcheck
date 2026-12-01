"""Shared types and the unfinished module boundaries."""

import pytest

from src.baseline import detect as detect_baseline
from src.cli import main
from src.evaluate import evaluate
from src.extract import extract_formulas
from src.models import canonical_error_type, score_counts
from src.mutate import generate
from src.structural_detector import detect as detect_structural


def test_score_counts_uses_standard_rates_and_zero_denominators():
    result = score_counts(2, 2, 0)
    assert result.tp == 2
    assert result.fp == 2
    assert result.fn == 0
    assert result.precision == 0.5
    assert result.recall == 1.0
    assert result.f1 == pytest.approx(2 / 3)

    empty = score_counts(0, 0, 0)
    assert (empty.precision, empty.recall, empty.f1) == (0.0, 0.0, 0.0)


def test_old_reference_label_maps_to_the_canonical_name():
    assert canonical_error_type("wrong_cell_reference") == "wrong_reference"
    with pytest.raises(ValueError):
        canonical_error_type("not_a_type")


def test_unfinished_entry_points_stay_explicit():
    with pytest.raises(NotImplementedError):
        extract_formulas("workbook.xlsx")
    with pytest.raises(NotImplementedError):
        detect_structural([])
    with pytest.raises(NotImplementedError):
        detect_baseline([])
    with pytest.raises(NotImplementedError):
        generate("clean.xlsx", "out", 1)
    with pytest.raises(NotImplementedError):
        evaluate([], [])
    assert main([]) == 2
