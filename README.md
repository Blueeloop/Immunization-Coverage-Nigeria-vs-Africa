# Immunization Coverage: Nigeria vs Africa

A portfolio analysis of Nigeria's routine immunization coverage against African peers, with a subnational and equity view from the 2023–24 Nigeria Demographic and Health Survey.

[Open the live dashboard](https://blueeloop.github.io/Immunization-Coverage-Nigeria-vs-Africa/dashboard.html)

## Headline findings

- Nigeria's 2025 WUENIC DTP3 estimate is **62.0%**, compared with an African country median of **84.5%**.
- Measles first-dose coverage is **56.0%**, compared with a median of **82.0%**.
- Both estimates are below their 2019 levels: DTP3 is down **4.0** percentage points and MCV1 is down **2.0** points.
- DHS 2023–24 shows wide internal variation: DTP3 ranges from **10.9% in Sokoto** to **94.6% in Cross River**.
- The DTP3 wealth gap is **49.6** percentage points between the lowest and highest wealth quintiles.

## What is in this project

- `src/fetch_data.py` downloads WUENIC trends, the DHS key-indicators PDF and Nigeria state boundaries.
- `src/build_coverage.py` parses DHS Table 15 and builds trend, peer, state and equity datasets.
- `src/generate_figures.py` produces the trend, stagnation, map and equity figures.
- `src/build_dashboard.py` builds the standalone dashboard and its GitHub Pages copy.
- `src/build_memo.py` generates the written analysis.
- `notes/data_notes.md` documents definitions, denominators and limitations.

## Reproduction

```bash
pip install -r requirements.txt
py -3 src/fetch_data.py
py -3 src/build_coverage.py
py -3 src/generate_figures.py
py -3 src/build_dashboard.py
py -3 src/build_memo.py
```

The dashboard can be opened locally from `dashboard/index.html`. GitHub Pages serves the `docs/` copy.

## Sources

- WHO/UNICEF Estimates of National Immunization Coverage, processed by Our World in Data.
- Nigeria Demographic and Health Survey 2023–24, Key Indicators Report, Table 15.
- geoBoundaries Nigeria ADM1.

WUENIC national estimates and DHS household survey results are kept in separate views because they use different methods, denominators and reference periods. See [data notes](notes/data_notes.md) for details.

## Processed data dictionary

All processed files are in `data/processed/`.

- `trend_dtp3.csv` and `trend_mcv1.csv` (42 rows each): `year`, `nigeria`, `africa_median`, `gap_to_median` (percentage points versus the African median) and `africa_countries` (the number of countries with a value that year).
- `nigeria_summary.csv` (84 rows): the trend fields plus `antigen` (`DTP3` or `MCV1`).
- `peer_snapshot.csv` (108 rows): one row per country and antigen for 2025, with `Entity`, `Code`, `Year`, `antigen`, `coverage_2025`, `coverage_2019` and `change_since_2019`.
- `state_dhs.csv` (37 rows) and `equity_dhs.csv` (7 rows): `label`, `state`, `dtp3`, `measles`, `fully_basic`, `no_vaccinations` (percentages) and `sample` (children aged 12-23 months). `equity_dhs.csv` adds `group_type` (`residence` or `wealth`).
- `dhs_national.csv` (1 row): the national DHS benchmark using the same DHS columns.

`notes/data_notes.md` explains why WUENIC and DHS estimates are kept separate.
