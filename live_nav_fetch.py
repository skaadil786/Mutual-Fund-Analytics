"""
Fetch historical NAV from mfapi.in for the six schemes specified in Day 1.
Run from the project root:
    python live_nav_fetch.py
"""
from pathlib import Path
import time
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "125497": "HDFC_Top_100_Direct",
    "119551": "SBI_Bluechip",
    "120503": "ICICI_Bluechip",
    "118632": "Nippon_Large_Cap",
    "119092": "Axis_Bluechip",
    "120841": "Kotak_Bluechip",
}
BASE_URL = "https://api.mfapi.in/mf/"

def fetch_scheme(code: str, name: str) -> pd.DataFrame:
    url = f"{BASE_URL}{code}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()

    metadata = payload.get("meta", {})
    records = payload.get("data", [])
    if not records:
        raise ValueError(f"No NAV records returned for {code} ({name}).")

    df = pd.DataFrame(records)
    required = {"date", "nav"}
    if not required.issubset(df.columns):
        raise ValueError(f"Unexpected API schema for {code}: {list(df.columns)}")

    df["amfi_code"] = str(code)
    df["scheme_name_api"] = metadata.get("scheme_name", name)
    df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["date", "nav"]).sort_values("date")
    return df[["amfi_code", "scheme_name_api", "date", "nav"]]

def main():
    for code, name in SCHEMES.items():
        try:
            df = fetch_scheme(code, name)
            output = RAW / f"live_nav_{code}_{name}.csv"
            df.to_csv(output, index=False)
            print(f"Saved {len(df):,} rows -> {output}")
            print(df.head(3).to_string(index=False))
        except requests.RequestException as exc:
            print(f"Network/API error for {code} ({name}): {exc}")
        except (ValueError, KeyError) as exc:
            print(f"Data/schema error for {code} ({name}): {exc}")
        time.sleep(0.5)

if __name__ == "__main__":
    main()
