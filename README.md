# Mutual Fund Analytics Platform

Bluestock Fintech Data Analyst Capstone | Day 1: Project Setup + Data Ingestion

## Project structure
- `data/raw/`: ten supplied source CSVs and fetched API NAV files
- `data/processed/`: reserved for cleaned datasets (Day 2)
- `notebooks/`: EDA notebooks
- `sql/`: database schema and SQL queries
- `dashboard/`: Power BI / Tableau assets
- `reports/`: data-quality and project reports

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Day 1 commands
```bash
python data_ingestion.py
python live_nav_fetch.py
```

`data_ingestion.py` prints each CSV's shape, dtypes and first five rows, inspects
fund-master categories, and compares AMFI codes between fund master and NAV history.
It writes `reports/day1_data_quality_summary.txt`.

`live_nav_fetch.py` requests six scheme codes from mfapi.in: HDFC Top 100 Direct
(125497), SBI Bluechip (119551), ICICI Bluechip (120503), Nippon Large Cap
(118632), Axis Bluechip (119092), and Kotak Bluechip (120841).

## Git
```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
git push -u origin main
```

Do not commit virtual environments, secrets, or API credentials.
