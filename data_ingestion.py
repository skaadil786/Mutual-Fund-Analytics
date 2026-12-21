"""
Day 1 - Mutual Fund Analytics: CSV ingestion and initial data-quality checks.
Run from the project root:
    python data_ingestion.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

DATASETS = sorted(RAW.glob("*.csv"))

def main():
    if len(DATASETS) != 10:
        raise FileNotFoundError(
            f"Expected 10 source CSV files in {RAW}, found {len(DATASETS)}."
        )

    report_lines = ["DAY 1 DATA INGESTION AND QUALITY SUMMARY", "=" * 48, ""]
    frames = {}

    for path in DATASETS:
        df = pd.read_csv(path)
        frames[path.stem] = df
        print(f"\n{'=' * 80}\n{path.name}\n{'=' * 80}")
        print("Shape:", df.shape)
        print("\nDtypes:\n", df.dtypes.to_string())
        print("\nHead:\n", df.head().to_string(index=False))

        report_lines += [
            f"{path.name}: {df.shape[0]} rows x {df.shape[1]} columns",
            f"Duplicate rows: {int(df.duplicated().sum())}",
            f"Missing cells: {int(df.isna().sum().sum())}",
            f"Columns: {', '.join(df.columns)}",
            ""
        ]

    master = frames["01_fund_master"]
    nav = frames["02_nav_history"]

    print("\nFUND MASTER DISTINCT VALUES")
    for col in ["fund_house", "category", "sub_category", "risk_category"]:
        if col in master.columns:
            values = sorted(master[col].dropna().astype(str).unique())
            print(f"\n{col} ({len(values)} unique):")
            for value in values:
                print(" -", value)
            report_lines.append(f"{col} ({len(values)} unique): {', '.join(values)}")

    # Compare codes as strings to avoid numeric/string dtype mismatches.
    master_codes = set(master["amfi_code"].dropna().astype(str).str.strip())
    nav_codes = set(nav["amfi_code"].dropna().astype(str).str.strip())
    missing_codes = sorted(master_codes - nav_codes)
    extra_codes = sorted(nav_codes - master_codes)

    validation = [
        "", "AMFI CODE VALIDATION",
        f"Unique codes in fund_master: {len(master_codes)}",
        f"Unique codes in nav_history: {len(nav_codes)}",
        f"Master codes missing from NAV history: {len(missing_codes)}",
        f"Extra codes in NAV history: {len(extra_codes)}",
        f"Missing codes: {missing_codes}",
        f"Extra codes: {extra_codes}",
    ]
    print("\n" + "\n".join(validation))
    report_lines.extend(validation)

    if "nav" in nav.columns:
        invalid_nav = int((pd.to_numeric(nav["nav"], errors="coerce") <= 0).sum())
        report_lines.append(f"NAV values <= 0: {invalid_nav}")
    if "date" in nav.columns:
        parsed_dates = pd.to_datetime(nav["date"], errors="coerce")
        report_lines.append(f"Unparseable NAV dates: {int(parsed_dates.isna().sum())}")

    (REPORTS / "day1_data_quality_summary.txt").write_text(
        "\n".join(report_lines), encoding="utf-8"
    )
    print(f"\nSaved report: {REPORTS / 'day1_data_quality_summary.txt'}")

if __name__ == "__main__":
    main()
