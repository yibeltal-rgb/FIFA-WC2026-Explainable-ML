"""
Dataset structure validation for the FIFA World Cup 2026
Explainable Machine Learning repository.

Run from the repository root:
    python scripts/01_validate_datasets.py

This script checks dataset files, structure, observation and outcome counts,
required columns, the ranking-difference formula, missingness, and file
checksums. The underlying team-match observations were also checked against
the official FIFA match reports for all 104 matches.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "verified"

PRIMARY_FILE = (
    "FIFA_WC2026_Analysis_Ready_Per90_M14_FIFA_Ranking_Verified_2026-11-06.xlsx"
)
RAW_TOTAL_FILE = (
    "FIFA_WC2026_Analysis_Ready_Raw_Total_M14_FIFA_Ranking_Verified_2026-11-09.xlsx"
)

EXPECTED_ROWS = 208
EXPECTED_MATCHES = 104
EXPECTED_WINS = 80
EXPECTED_NON_WINS = 128

PRIMARY_PREDICTORS = [
    "Ranking_Difference",
    "Attempts_on_Target_per90",
    "Corner_Kicks_per90",
    "Crosses_per90",
    "Ball_Possession_%",
    "Completed_Passes_per90",
    "Completed_Line_Breaks_per90",
    "Defensive_Pressures_per90",
    "Forced_Turnovers_per90",
    "Second_Balls_per90",
    "Saves_per90",
    "Save_percentage",
    "Distance_per_90_recalculated",
    "Zone4_per90",
]

REQUIRED_PRIMARY_COLUMNS = [
    "Match_ID",
    "Team",
    "Opponent",
    "Win_Binary",
    "Tournament_Phase",
    "FIFA_Ranking",
    "Opponent_FIFA_Ranking",
    *PRIMARY_PREDICTORS,
]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file_obj:
        for chunk in iter(lambda: file_obj.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fail(message: str) -> None:
    raise ValueError(message)


def check_common_structure(df: pd.DataFrame, label: str) -> None:
    if len(df) != EXPECTED_ROWS:
        fail(f"{label}: expected {EXPECTED_ROWS} rows; found {len(df)}.")

    if "Match_ID" not in df.columns:
        fail(f"{label}: missing required Match_ID column.")

    match_counts = df.groupby("Match_ID", dropna=False).size()
    if len(match_counts) != EXPECTED_MATCHES:
        fail(
            f"{label}: expected {EXPECTED_MATCHES} unique matches; "
            f"found {len(match_counts)}."
        )
    if not (match_counts == 2).all():
        fail(f"{label}: not every match has exactly two team observations.")

    if "Win_Binary" not in df.columns:
        fail(f"{label}: missing Win_Binary outcome column.")

    outcome_counts = df["Win_Binary"].value_counts(dropna=False).to_dict()
    if outcome_counts.get(1, 0) != EXPECTED_WINS:
        fail(f"{label}: expected {EXPECTED_WINS} wins; got {outcome_counts}.")
    if outcome_counts.get(0, 0) != EXPECTED_NON_WINS:
        fail(
            f"{label}: expected {EXPECTED_NON_WINS} non-wins; "
            f"got {outcome_counts}."
        )

    required_ranking = {"Ranking_Difference", "FIFA_Ranking", "Opponent_FIFA_Ranking"}
    missing_ranking = sorted(required_ranking.difference(df.columns))
    if missing_ranking:
        fail(f"{label}: missing ranking columns: {missing_ranking}")

    expected_difference = df["Opponent_FIFA_Ranking"] - df["FIFA_Ranking"]
    if not (expected_difference == df["Ranking_Difference"]).all():
        fail(f"{label}: Ranking_Difference formula check failed.")

    print(f"\n[{label}]")
    print(f"Rows: {len(df)}")
    print(f"Unique matches: {df['Match_ID'].nunique()}")
    print(f"Outcome counts: {outcome_counts}")
    print("Two observations per match: PASS")
    print("Ranking_Difference formula: PASS")


def main() -> int:
    if not DATA_DIR.is_dir():
        print(f"ERROR: data directory not found: {DATA_DIR}", file=sys.stderr)
        return 1

    primary_path = DATA_DIR / PRIMARY_FILE
    raw_path = DATA_DIR / RAW_TOTAL_FILE

    for path in (primary_path, raw_path):
        if not path.is_file():
            print(f"ERROR: required dataset not found: {path}", file=sys.stderr)
            return 1

    try:
        primary = pd.read_excel(primary_path, sheet_name="Sheet1")
        missing = sorted(set(REQUIRED_PRIMARY_COLUMNS).difference(primary.columns))
        if missing:
            fail(f"Primary per-90 workbook is missing columns: {missing}")

        check_common_structure(primary, "PRIMARY PER-90 DATASET")

        phase_counts = (
            primary[["Match_ID", "Tournament_Phase"]]
            .drop_duplicates()["Tournament_Phase"]
            .value_counts(dropna=False)
            .to_dict()
        )
        print(f"Match counts by phase: {phase_counts}")

        print("\nPrimary predictor missing-value counts:")
        print(primary[PRIMARY_PREDICTORS].isna().sum().to_string())

        raw = pd.read_excel(raw_path, sheet_name="Sheet1")
        check_common_structure(raw, "RAW-TOTAL SENSITIVITY DATASET")

        print("\nFile checksums:")
        print(f"{PRIMARY_FILE}\n  SHA-256: {sha256_file(primary_path)}")
        print(f"{RAW_TOTAL_FILE}\n  SHA-256: {sha256_file(raw_path)}")

        print(
            "\nAUDIT SCOPE NOTE:\n"
            "These checks verify file presence, structure, match-row counts, "
            "outcome counts, and the ranking-difference formula. They do not "
            "independently re-audit every source statistic. The underlying "
            "team-match observations were checked against the official FIFA "
            "match reports for all 104 matches."
        )
        print("\nRESULT: STRUCTURAL CHECKS PASSED")
        return 0

    except Exception as exc:
        print(f"\nAUDIT FAILED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
