"""Summarize a CSV file using only the Python standard library."""

import argparse
import csv
from pathlib import Path


def summarize_csv(path: Path) -> dict:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        columns = reader.fieldnames or []
    empty_cells = sum(
        1
        for row in rows
        for value in row.values()
        if value is None or value.strip() == ""
    )
    return {
        "row_count": len(rows),
        "columns": columns,
        "empty_cells": empty_cells,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize a CSV file.")
    parser.add_argument("file", type=Path, help="CSV file to summarize")
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"File does not exist: {args.file}")

    summary = summarize_csv(args.file)
    print(f"Rows: {summary['row_count']}")
    print(f"Columns ({len(summary['columns'])}): {', '.join(summary['columns'])}")
    print(f"Empty cells: {summary['empty_cells']}")


if __name__ == "__main__":
    main()
