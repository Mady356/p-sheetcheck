"""Checks for the dependency graph brought over from Aneesh's branch."""

from openpyxl import Workbook

from src.dependency_graph import build_dependency_graph


def test_example_workbook_edges():
    graph = build_dependency_graph("examples/clean/dependency_test.xlsx")

    assert set(graph.edges) == {
        ("Sheet1!A1", "Sheet1!C1"),
        ("Sheet1!B1", "Sheet1!C1"),
        ("Sheet1!C1", "Sheet1!D1"),
        ("Sheet1!A1", "Sheet1!E1"),
        ("Sheet1!B1", "Sheet1!E1"),
    }
    assert list(graph.predecessors("Sheet1!C1")) == ["Sheet1!A1", "Sheet1!B1"]
    assert list(graph.successors("Sheet1!C1")) == ["Sheet1!D1"]


def test_sales_profit_depends_on_revenue_and_total_cost():
    graph = build_dependency_graph("examples/clean/sales.xlsx")

    assert set(graph.predecessors("Sales!I2")) == {"Sales!E2", "Sales!H2"}
    assert set(graph.predecessors("Sales!E2")) == {"Sales!B2", "Sales!C2"}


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
