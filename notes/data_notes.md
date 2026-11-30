# Data notes

## Sources

### WHO/UNICEF WUENIC estimates

The national trend analysis uses Our World in Data's processed copies of the WHO/UNICEF Estimates of National Immunization Coverage. These combine country-reported administrative data, official estimates and surveys, then apply the WUENIC estimation rules.

- DTP3: `https://ourworldindata.org/grapher/share-of-children-immunized-dtp3.csv?v=1&csvType=full&useColumnShortNames=false`
- MCV1: `https://ourworldindata.org/grapher/share-of-children-vaccinated-against-measles.csv?v=1&csvType=full&useColumnShortNames=false`
- Original source: WHO/UNICEF Estimates of National Immunization Coverage, 2025 revision.

### Nigeria DHS 2023–24

State and equity estimates come from Table 15 of the Nigeria Demographic and Health Survey 2023–24 Key Indicators Report.

- PDF: `https://dhsprogram.com/pubs/pdf/PR157/PR157.pdf`
- Sample: children age 12–23 months for DTP3, measles and fully vaccinated with basic antigens.
- Vaccination status is based on a vaccination card or the mother's report.

### Boundaries

Nigeria state boundaries come from geoBoundaries ADM1.

- `https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/9469f09/releaseData/gbOpen/NGA/ADM1/geoBoundaries-NGA-ADM1.geojson`

## Definitions

- **DTP3:** third dose of diphtheria-tetanus-pertussis-containing vaccine.
- **Measles:** first dose of measles-containing vaccine among children age 12–23 months in the DHS table; MCV1 in WUENIC.
- **Fully vaccinated:** BCG, three doses of DPT-containing vaccine, three doses of polio vaccine and one dose of measles vaccine.
- **African peer median:** unweighted median across African countries with a value in the given year.
- **Stagnation:** change in coverage between 2019 and the latest WUENIC year. Values at or below zero indicate no improvement since the pre-pandemic baseline.

## Comparability rules

- WUENIC and DHS are not interchangeable. WUENIC is a modelled national estimate; DHS is a household survey with a different denominator and age window.
- DHS state values are not directly comparable to WUENIC national values.
- National trend charts use WUENIC only.
- State and equity charts use DHS only.
- Peer comparisons use country medians, not population-weighted regional averages.

## Watch-outs

- Survey and administrative data can disagree because of denominator differences, recording practices and recall.
- DHS allows maternal recall when no card is seen, which can introduce recall bias.
- Some DHS state estimates are based on small samples and are shown in parentheses in the source.
- WUENIC values are revised annually as new empirical data become available.
- 2025 values for non-reporting countries may be extrapolated from prior years.
