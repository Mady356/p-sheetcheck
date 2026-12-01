"""Command line entry point.

shortcut: no analysis yet, Andre implements ``python -m src.cli`` in week 2.
"""

from __future__ import annotations

import sys


def main(argv: list[str] | None = None) -> int:
    """Analyze a workbook and print suspicious cells."""
    del argv
    print(
        "p-SheetCheck CLI is not implemented. Owner: Andre, week 2.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
