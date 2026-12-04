"""Directed cell-dependency graph and graph anomaly detector.

An edge runs from a referenced cell to the formula that uses it.
Whole-column refs, whole-row refs, and names are skipped.
Ranges larger than 10,000 cells are skipped.
"""

import re
from collections import Counter, defaultdict

import networkx as nx
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
from openpyxl.utils.cell import (
    range_boundaries,
    get_column_letter,
    coordinate_to_tuple,
)

from src.models import Finding


def build_dependency_graph(path):
    workbook = load_workbook(path, data_only=False)
    graph = nx.DiGraph()

    for sheet in workbook.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type != "f":
                    continue

                formula_cell = f"{sheet.title}!{cell.coordinate}"
                graph.add_node(formula_cell)

                for token in Tokenizer(cell.value).items:
                    if token.type != "OPERAND" or token.subtype != "RANGE":
                        continue

                    reference = token.value

                    if "!" in reference:
                        sheet_name, reference = reference.rsplit("!", 1)
                        sheet_name = sheet_name.strip("'")
                    else:
                        sheet_name = sheet.title

                    reference = reference.replace("$", "")

                    if re.fullmatch(r"[A-Za-z]{1,3}[1-9][0-9]*", reference):
                        graph.add_edge(
                            f"{sheet_name}!{reference.upper()}",
                            formula_cell
                        )

                    elif ":" in reference:
                        try:
                            min_col, min_row, max_col, max_row = (
                                range_boundaries(reference)
                            )

                            if None in (min_col, min_row, max_col, max_row):
                                continue

                            if ((max_col - min_col + 1)
                                    * (max_row - min_row + 1) > 10000):
                                continue

                            for r in range(min_row, max_row + 1):
                                for c in range(min_col, max_col + 1):
                                    ref = f"{get_column_letter(c)}{r}"
                                    graph.add_edge(
                                        f"{sheet_name}!{ref}",
                                        formula_cell
                                    )

                        except (TypeError, ValueError):
                            pass

    workbook.close()
    return graph


def _signature_from_graph(graph, sheet, coordinate):
    """Calculate relative offsets using an existing graph."""
    row, col = coordinate_to_tuple(coordinate.upper())
    node = f"{sheet}!{coordinate.upper()}"

    offsets = []

    if node not in graph:
        return tuple()

    for precedent in graph.predecessors(node):
        _, ref = precedent.rsplit("!", 1)
        ref_row, ref_col = coordinate_to_tuple(ref)

        offsets.append((ref_row - row, ref_col - col))

    return tuple(sorted(offsets))


def dependency_signature(path, sheet, coordinate):
    """Return a sorted tuple of (row offset, column offset)
    pairs for each direct precedent of a formula.

    Absolute and relative references are treated the same
    because the graph removes dollar signs.

    Repeated references to the same cell are collapsed by
    the directed graph. Sheet identity is not included
    in the offsets.
    """
    graph = build_dependency_graph(path)

    return _signature_from_graph(graph, sheet, coordinate)


def detect_graph(path) -> list[Finding]:
    """Flag formulas whose dependency signature differs
    from the dominant signature in the same column.
    """
    graph = build_dependency_graph(path)
    workbook = load_workbook(path, data_only=False)

    findings = []

    for sheet in workbook.worksheets:
        columns = defaultdict(list)

        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type != "f":
                    continue

                signature = _signature_from_graph(
                    graph, sheet.title, cell.coordinate
                )

                columns[cell.column].append(
                    (cell.coordinate, signature)
                )

        for formulas in columns.values():
            if len(formulas) < 3:
                continue

            counts = Counter(
                signature for _, signature in formulas
            )

            dominant, count = counts.most_common(1)[0]

            if count <= len(formulas) / 2:
                continue

            for coordinate, signature in formulas:
                if signature != dominant:
                    findings.append(
                        Finding(
                            workbook=str(path),
                            sheet=sheet.title,
                            cell=coordinate,
                            detector="graph",
                            anomaly_type="dependency_mismatch",
                            observed_pattern=str(signature),
                            expected_pattern=str(dominant),
                            explanation=(
                                f"Unusual dependency offsets: "
                                f"{signature}; expected {dominant}"
                            )
                        )
                    )

    workbook.close()
    return findings


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python -m src.dependency_graph workbook.xlsx")
        sys.exit(1)

    graph = build_dependency_graph(sys.argv[1])

    print("Nodes:", graph.number_of_nodes())
    print("Edges:", graph.number_of_edges())

    for node in graph.nodes:
        if graph.in_degree(node) > 0:
            print(f"\nFormula cell: {node}")
            print("Depends on:", list(graph.predecessors(node)))
            print("Used by:", list(graph.successors(node)))
            