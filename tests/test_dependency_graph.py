"""Tests for dependency graph construction and anomaly detection."""

from openpyxl import Workbook

from src.dependency_graph import (
    build_dependency_graph,
    dependency_signature,
    detect_graph,
)


def test_example_workbook_edges():
    graph = build_dependency_graph(
        "examples/clean/dependency_test.xlsx"
    )

    assert set(graph.edges) == {
        ("Sheet1!A1", "Sheet1!C1"),
        ("Sheet1!B1", "Sheet1!C1"),
        ("Sheet1!C1", "Sheet1!D1"),
        ("Sheet1!A1", "Sheet1!E1"),
        ("Sheet1!B1", "Sheet1!E1"),
    }

    assert list(graph.predecessors("Sheet1!C1")) == [
        "Sheet1!A1", "Sheet1!B1"
    ]

    assert list(graph.successors("Sheet1!C1")) == [
        "Sheet1!D1"
    ]


def test_sales_profit_depends_on_revenue_and_total_cost():
    graph = build_dependency_graph("examples/clean/sales.xlsx")

    assert set(graph.predecessors("Sales!I2")) == {
        "Sales!E2", "Sales!H2"
    }

    assert set(graph.predecessors("Sales!E2")) == {
        "Sales!B2", "Sales!C2"
    }


def test_cross_sheet_reference_and_skipped_whole_column(tmp_path):
    workbook = Workbook()

    first = workbook.active
    first.title = "Inputs"
    first["A1"] = 10

    second = workbook.create_sheet("Calc")
    second["B2"] = "=Inputs!A1+1"
    second["C2"] = "=SUM(A:A)"

    path = tmp_path / "refs.xlsx"
    workbook.save(path)
    workbook.close()

    graph = build_dependency_graph(path)

    assert ("Inputs!A1", "Calc!B2") in graph.edges
    assert graph.in_degree("Calc!C2") == 0


def test_dependency_signature(tmp_path):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Sheet1"

    sheet["C1"] = "=A1+B1"
    sheet["C2"] = "=A2+B2"
    sheet["C3"] = "=A3+B3"
    sheet["C4"] = "=A4+B3"

    path = tmp_path / "signature_test.xlsx"
    workbook.save(path)
    workbook.close()

    expected = ((0, -2), (0, -1))

    assert dependency_signature(path, "Sheet1", "C1") == expected
    assert dependency_signature(path, "Sheet1", "C2") == expected
    assert dependency_signature(path, "Sheet1", "C3") == expected

    assert dependency_signature(
        path, "Sheet1", "C4"
    ) == ((-1, -1), (0, -2))


def test_graph_detector(tmp_path):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Sheet1"

    sheet["C1"] = "=A1+B1"
    sheet["C2"] = "=A2+B2"
    sheet["C3"] = "=A3+B3"
    sheet["C4"] = "=A4+B3"

    path = tmp_path / "graph_test.xlsx"
    workbook.save(path)
    workbook.close()

    findings = detect_graph(path)

    assert len(findings) == 1
    assert findings[0].cell == "C4"
    assert findings[0].sheet == "Sheet1"
    assert findings[0].detector == "graph"
    assert findings[0].workbook == str(path)
    assert findings[0].observed_pattern == str(
        ((-1, -1), (0, -2))
    )
    assert findings[0].expected_pattern == str(
        ((0, -2), (0, -1))
    )