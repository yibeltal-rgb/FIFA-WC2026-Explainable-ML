"""
Read-only audit of dataset references in the primary reproducible notebook.

Run from the repository root:
    python scripts/02_audit_notebook_inputs.py

This script does not execute or modify the notebook.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "01_Reproducible_Analysis.ipynb"

EXPECTED_FILES = [
    "FIFA_WC2026_Analysis_Ready_Per90_M14_FIFA_Ranking_Verified_2026-11-06.xlsx",
    "FIFA_WC2026_Analysis_Ready_Raw_Total_M14_FIFA_Ranking_Verified_2026-11-09.xlsx",
]
SEARCH_TERMS = (
    "read_excel", "read_csv", ".xlsx", ".csv",
    "DATA_DIR", "data/verified", "data\\verified",
    "FIFA_WC2026_Analysis_Ready",
)

def main() -> int:
    if not NOTEBOOK.is_file():
        print(f"ERROR: notebook not found: {NOTEBOOK}", file=sys.stderr)
        return 1

    try:
        notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: could not read notebook JSON: {exc}", file=sys.stderr)
        return 2

    cells = notebook.get("cells", [])
    print(f"Notebook: {NOTEBOOK.relative_to(ROOT)}")
    print(f"Total cells: {len(cells)}")
    print("Mode: READ-ONLY; notebook was not executed or modified.")

    found = {name: False for name in EXPECTED_FILES}
    relevant_count = 0

    for cell_index, cell in enumerate(cells):
        source = cell.get("source", "")
        if isinstance(source, list):
            source = "".join(source)
        if not isinstance(source, str):
            continue

        lines = source.splitlines()
        matched = []
        for line_number, line in enumerate(lines, start=1):
            if any(term.lower() in line.lower() for term in SEARCH_TERMS):
                matched.append((line_number, line.strip()))
            for name in EXPECTED_FILES:
                if name.lower() in line.lower():
                    found[name] = True

        if matched:
            relevant_count += len(matched)
            print(f"\n--- CELL {cell_index} ({cell.get('cell_type', 'unknown')}) ---")
            for line_number, line in matched:
                print(f"{line_number}: {line[:300]}")

    print("\n--- EXACT DATASET NAME CHECK ---")
    for name, present in found.items():
        print(f"{'FOUND' if present else 'NOT FOUND'}: {name}")

    if relevant_count == 0:
        print("\nNo dataset-loading or data-path references were detected.")
    print("\nNOTE: This is a reference inspection only. It does not prove that")
    print("the notebook runs successfully or that its outputs are reproducible.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
