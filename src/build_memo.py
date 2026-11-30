from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"


def state_table(frame: pd.DataFrame, ascending: bool) -> str:
    rows = frame.sort_values("dtp3", ascending=ascending).head(5)
    lines = ["| State | DTP3 | Fully vaccinated | Sample |", "|---|---:|---:|---:|"]
    for _, row in rows.iterrows():
        lines.append(
            f"| {row['state']} | {float(row['dtp3']):.1f}% | {float(row['fully_basic']):.1f}% | {int(row['sample']):,} |"
        )
    return "\n".join(lines)


def main() -> None:
    summary = pd.read_csv(PROCESSED / "nigeria_summary.csv")
    peer = pd.read_csv(PROCESSED / "peer_snapshot.csv")
    states = pd.read_csv(PROCESSED / "state_dhs.csv")
    equity = pd.read_csv(PROCESSED / "equity_dhs.csv")
    national = pd.read_csv(PROCESSED / "dhs_national.csv").iloc[0]

    latest = summary[summary["year"] == 2025].set_index("antigen")
    nigeria_peer = peer[peer["Code"] == "NGA"].set_index("antigen")
    wealth = equity[equity["group_type"] == "wealth"].set_index("label")
    residence = equity[equity["group_type"] == "residence"].set_index("label")

    dtp3_rank_frame = (
        peer[peer["antigen"] == "DTP3"]
        .sort_values("coverage_2025", ascending=False)
        .reset_index(drop=True)
    )
    dtp3_rank = int(dtp3_rank_frame.index[dtp3_rank_frame["Code"].eq("NGA")][0] + 1)
    peer_total = int(len(dtp3_rank_frame))

    dtp3 = latest.loc["DTP3"]
    mcv1 = latest.loc["MCV1"]
    dtp3_change = float(nigeria_peer.loc["DTP3", "change_since_2019"])
    mcv1_change = float(nigeria_peer.loc["MCV1", "change_since_2019"])
    wealth_gap = float(wealth.loc["Highest", "dtp3"] - wealth.loc["Lowest", "dtp3"])
    residence_gap = float(residence.loc["Urban", "dtp3"] - residence.loc["Rural", "dtp3"])
    dhs_wuenic_gap = float(dtp3["nigeria"] - national["dtp3"])

    memo = f"""# Immunization Coverage: Nigeria vs Africa

## Headline

Nigeria's 2025 WUENIC estimates remain far below the African country median. DTP3 is estimated at {float(dtp3['nigeria']):.1f}%, compared with a median of {float(dtp3['africa_median']):.1f}% across African countries. Measles first-dose coverage is {float(mcv1['nigeria']):.1f}%, compared with a median of {float(mcv1['africa_median']):.1f}%. Nigeria ranks {dtp3_rank} of {peer_total} African countries by 2025 DTP3 estimate.

Both national estimates are also below their 2019 levels: DTP3 is down {abs(dtp3_change):.1f} percentage points and MCV1 is down {abs(mcv1_change):.1f} points. That places Nigeria among the countries where routine coverage has not recovered to the pre-2020 baseline.

## National trend

![DTP3 trend](figures/dtp3_trend.png)

![Measles trend](figures/mcv1_trend.png)

The DTP3 gap to the African median is {abs(float(dtp3['gap_to_median'])):.1f} percentage points. The MCV1 gap is {abs(float(mcv1['gap_to_median'])):.1f} points. These are unweighted medians across African countries with an estimate in each year, so they describe a typical country rather than the population-weighted regional average.

![Change since 2019](figures/stagnation.png)

The stagnation view uses the change between 2019 and 2025. Countries with negative values had lower coverage in 2025 than in 2019. Nigeria appears in the comparison even though it sits close to the bottom of the ranking.

## State variation

The DHS 2023–24 survey gives a different, subnational view. Among children age 12–23 months, the survey reports {float(national['dtp3']):.1f}% DTP3, {float(national['measles']):.1f}% measles vaccination and {float(national['fully_basic']):.1f}% fully vaccinated with basic antigens. These values are not interchangeable with WUENIC national estimates; they use a household survey frame and a specific age window.

![DTP3 by state](figures/state_dtp3_map.png)

![Fully vaccinated by state](figures/state_fully_map.png)

### Lowest DTP3 states

{state_table(states, True)}

### Highest DTP3 states

{state_table(states, False)}

DTP3 ranges from {float(states['dtp3'].min()):.1f}% in {states.loc[states['dtp3'].idxmin(), 'state']} to {float(states['dtp3'].max()):.1f}% in {states.loc[states['dtp3'].idxmax(), 'state']}. The spread is wide, but some state estimates have small sample sizes and are marked in parentheses in the source report.

## Equity

![Coverage by wealth quintile](figures/equity_wealth.png)

![Coverage by residence](figures/equity_residence.png)

DTP3 coverage rises from {float(wealth.loc['Lowest', 'dtp3']):.1f}% in the lowest wealth quintile to {float(wealth.loc['Highest', 'dtp3']):.1f}% in the highest, a gap of {wealth_gap:.1f} percentage points. The urban-rural gap is {residence_gap:.1f} points on DTP3. Measles vaccination shows a similar pattern.

## Interpretation

- The WUENIC series answers a national trend question; the DHS series answers a subnational and equity question.
- WUENIC's 2025 DTP3 estimate is {dhs_wuenic_gap:.1f} points above the DHS 2023–24 estimate. The difference should be treated as a method and denominator issue, not as a contradiction.
- The clearest descriptive finding is that Nigeria is below the African peer median on both antigens and has a large internal spread by state and wealth group.
- No causal claim is made here. The data identify where coverage is low and where it has not improved; they do not by themselves explain why.

## Method

National trends and peer rankings use WHO/UNICEF WUENIC estimates processed by Our World in Data. State and equity values come from Table 15 of the Nigeria DHS 2023–24 Key Indicators Report. State boundaries come from geoBoundaries ADM1. Full definitions and caveats are in [data notes](../notes/data_notes.md).

## Reproduction

```bash
pip install -r requirements.txt
py -3 src/fetch_data.py
py -3 src/build_coverage.py
py -3 src/generate_figures.py
py -3 src/build_dashboard.py
py -3 src/build_memo.py
```
"""
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "memo.md").write_text(memo, encoding="utf-8")
    print("Wrote reports/memo.md")


if __name__ == "__main__":
    main()
