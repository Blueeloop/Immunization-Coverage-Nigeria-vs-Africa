# Immunization Coverage: Nigeria vs Africa

## Headline

Nigeria's 2025 WUENIC estimates remain far below the African country median. DTP3 is estimated at 62.0%, compared with a median of 84.5% across African countries. Measles first-dose coverage is 56.0%, compared with a median of 82.0%. Nigeria ranks 52 of 54 African countries by 2025 DTP3 estimate.

Both national estimates are also below their 2019 levels: DTP3 is down 4.0 percentage points and MCV1 is down 2.0 points. That places Nigeria among the countries where routine coverage has not recovered to the pre-2020 baseline.

## National trend

![DTP3 trend](figures/dtp3_trend.png)

![Measles trend](figures/mcv1_trend.png)

The DTP3 gap to the African median is 22.5 percentage points. The MCV1 gap is 26.0 points. These are unweighted medians across African countries with an estimate in each year, so they describe a typical country rather than the population-weighted regional average.

![Change since 2019](figures/stagnation.png)

The stagnation view uses the change between 2019 and 2025. Countries with negative values had lower coverage in 2025 than in 2019. Nigeria appears in the comparison even though it sits close to the bottom of the ranking.

## State variation

The DHS 2023–24 survey gives a different, subnational view. Among children age 12–23 months, the survey reports 53.4% DTP3, 51.4% measles vaccination and 39.4% fully vaccinated with basic antigens. These values are not interchangeable with WUENIC national estimates; they use a household survey frame and a specific age window.

![DTP3 by state](figures/state_dtp3_map.png)

![Fully vaccinated by state](figures/state_fully_map.png)

### Lowest DTP3 states

| State | DTP3 | Fully vaccinated | Sample |
|---|---:|---:|---:|
| Sokoto | 10.9% | 8.4% | 196 |
| Zamfara | 12.6% | 9.6% | 199 |
| Kebbi | 13.1% | 9.7% | 167 |
| Kwara | 34.9% | 28.1% | 81 |
| Niger | 36.7% | 28.3% | 237 |

### Highest DTP3 states

| State | DTP3 | Fully vaccinated | Sample |
|---|---:|---:|---:|
| Cross River | 94.6% | 68.6% | 43 |
| Lagos | 87.6% | 66.1% | 177 |
| Delta | 85.7% | 68.1% | 115 |
| Federal Capital Territory | 84.8% | 45.6% | 83 |
| Edo | 84.5% | 58.4% | 56 |

DTP3 ranges from 10.9% in Sokoto to 94.6% in Cross River. The spread is wide, but some state estimates have small sample sizes and are marked in parentheses in the source report.

## Equity

![Coverage by wealth quintile](figures/equity_wealth.png)

![Coverage by residence](figures/equity_residence.png)

DTP3 coverage rises from 35.7% in the lowest wealth quintile to 85.3% in the highest, a gap of 49.6 percentage points. The urban-rural gap is 19.9 points on DTP3. Measles vaccination shows a similar pattern.

## Interpretation

- The WUENIC series answers a national trend question; the DHS series answers a subnational and equity question.
- WUENIC's 2025 DTP3 estimate is 8.6 points above the DHS 2023–24 estimate. The difference should be treated as a method and denominator issue, not as a contradiction.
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
