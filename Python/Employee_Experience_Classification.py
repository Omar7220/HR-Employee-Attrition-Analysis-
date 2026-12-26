"""Classify employees by total working years and summarize each group.

Usage:
    python Employee_Experience_Classification.py --input "path/to/HR-Employee-Attrition.xlsx"

Expected input column: TotalWorkingYears
"""
from argparse import ArgumentParser
from pathlib import Path

import pandas as pd


def classify_experience(years: float) -> str:
    """Return the experience band for an employee."""
    if pd.isna(years):
        return "Unknown"
    if years < 5:
        return "Junior"
    if years < 10:
        return "Mid"
    return "Senior"


def main() -> None:
    parser = ArgumentParser(description="Classify employees by total working years.")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("HR-Employee-Attrition.xlsx"),
        help="Path to the source Excel dataset (default: ./HR-Employee-Attrition.xlsx)",
    )
    args = parser.parse_args()

    if not args.input.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {args.input}. Provide its path with --input."
        )

    df = pd.read_excel(args.input)
    required_column = "TotalWorkingYears"
    if required_column not in df.columns:
        raise ValueError(f"Required column '{required_column}' was not found in the dataset.")

    df[required_column] = pd.to_numeric(df[required_column], errors="coerce")
    df["ExperienceLevel"] = df[required_column].apply(classify_experience)

    order = ["Junior", "Mid", "Senior", "Unknown"]
    summary = (
        df.groupby("ExperienceLevel")
        .size()
        .reindex(order, fill_value=0)
        .rename_axis("ExperienceLevel")
        .reset_index(name="EmployeeCount")
    )

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
