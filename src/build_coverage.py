import re
from pathlib import Path

import pandas as pd
import pdfplumber

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

AFRICAN_CODES = {
    "DZA", "AGO", "BEN", "BWA", "BFA", "BDI", "CMR", "CPV", "CAF", "TCD",
    "COM", "COG", "COD", "DJI", "EGY", "GNQ", "ERI", "ETH", "GAB", "GMB",
    "GHA", "GIN", "GNB", "CIV", "KEN", "LSO", "LBR", "LBY", "MDG", "MWI",
    "MLI", "MRT", "MUS", "MAR", "MOZ", "NAM", "NER", "NGA", "RWA", "STP",
    "SEN", "SYC", "SLE", "SOM", "ZAF", "SSD", "SDN", "SWZ", "TZA", "TGO",
    "TUN", "UGA", "ZMB", "ZWE",
}

STATES = [
    "FCT-Abuja", "Benue", "Kogi", "Kwara", "Nasarawa", "Niger", "Plateau",
    "Adamawa", "Bauchi", "Borno", "Gombe", "Taraba", "Yobe", "Jigawa",
    "Kaduna", "Kano", "Katsina", "Kebbi", "Sokoto", "Zamfara", "Abia",
    "Anambra", "Ebonyi", "Enugu", "Imo", "Akwa Ibom", "Bayelsa", "Cross River",
    "Delta", "Edo", "Rivers", "Ekiti", "Lagos", "Ogun", "Ondo", "Osun", "Oyo",
]

EQUITY_GROUPS = ["Urban", "Rural", "Lowest", "Second", "Middle", "Fourth", "Highest"]

STATE_NAMES = {
    "FCT-Abuja": "Federal Capital Territory",
    "Nasarawa": "Nasarawa",
}

COLUMNS = {
    "bcg": 0,
    "dtp3": 4,
    "measles": 17,
    "fully_basic": 20,
    "no_vaccinations": 22,
    "sample": 23,
}


def read_trend(filename: str, value_column: str, antigen: str) -> pd.DataFrame:
    frame = pd.read_csv(RAW / filename)
    return frame[["Entity", "Code", "Year", value_column]].rename(
        columns={value_column: "coverage"}
    ).assign(antigen=antigen)


def build_trends() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    dtp3 = read_trend(
        "wuenic_dtp3.csv",
        "Diphtheria/tetanus/pertussis (DTP3)",
        "DTP3",
    )
    mcv1 = read_trend(
        "wuenic_mcv1.csv",
        "Measles, first dose (MCV1)",
        "MCV1",
    )
    trends = pd.concat([dtp3, mcv1], ignore_index=True)
    trends = trends[trends["Code"].isin(AFRICAN_CODES)].dropna(subset=["coverage"])

    median = (
        trends.groupby(["Year", "antigen"])["coverage"]
        .median()
        .rename("africa_median")
        .reset_index()
    )
    country_count = (
        trends.groupby(["Year", "antigen"])["coverage"]
        .count()
        .rename("africa_countries")
        .reset_index()
    )
    nigeria = (
        trends[trends["Code"] == "NGA"][["Year", "antigen", "coverage"]]
        .rename(columns={"coverage": "nigeria"})
    )
    benchmarks = nigeria.merge(median, on=["Year", "antigen"]).merge(
        country_count, on=["Year", "antigen"]
    )
    benchmarks["gap_to_median"] = benchmarks["nigeria"] - benchmarks["africa_median"]

    latest = trends[trends["Year"] == 2025].copy()
    baseline = trends[trends["Year"] == 2019][["Code", "antigen", "coverage"]].rename(
        columns={"coverage": "coverage_2019"}
    )
    peer = latest.merge(baseline, on=["Code", "antigen"], how="left")
    peer["change_since_2019"] = peer["coverage"] - peer["coverage_2019"]
    peer = peer.rename(columns={"coverage": "coverage_2025"})
    peer = peer.sort_values(["antigen", "change_since_2019", "coverage_2025"])

    summary_rows = []
    for _, row in benchmarks.iterrows():
        summary_rows.append(
            {
                "antigen": row["antigen"],
                "year": int(row["Year"]),
                "nigeria": row["nigeria"],
                "africa_median": row["africa_median"],
                "gap_to_median": row["gap_to_median"],
                "africa_countries": int(row["africa_countries"]),
            }
        )
    summary = pd.DataFrame(summary_rows)

    return benchmarks, peer, summary


def extract_numbers(line: str) -> list[float]:
    return [
        float(value.replace(",", ""))
        for value in re.findall(r"\(?(\d[\d,]*(?:\.\d+)?)\)?", line)
    ]


def parse_dhs_rows() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    lines = []
    with pdfplumber.open(RAW / "nga_dhs_2023_24_pr157.pdf") as document:
        for page in document.pages:
            text = page.extract_text() or ""
            if "Table 15" in text:
                lines.extend(line.strip() for line in text.splitlines() if line.strip())

    labels = STATES + EQUITY_GROUPS + ["Total"]
    parsed = {}
    for line in lines:
        for label in labels:
            if not line.startswith(label + " "):
                continue
            values = extract_numbers(line[len(label):])
            if len(values) >= 24:
                parsed[label] = values
            break

    missing = [label for label in labels if label not in parsed]
    if missing:
        raise ValueError(f"Missing DHS rows: {missing}")

    def make_row(label: str) -> dict:
        values = parsed[label]
        return {
            "label": label,
            "state": STATE_NAMES.get(label, label),
            "dtp3": values[COLUMNS["dtp3"]],
            "measles": values[COLUMNS["measles"]],
            "fully_basic": values[COLUMNS["fully_basic"]],
            "no_vaccinations": values[COLUMNS["no_vaccinations"]],
            "sample": int(values[COLUMNS["sample"]]),
        }

    state_rows = [make_row(label) for label in STATES]
    equity_rows = []
    for label in EQUITY_GROUPS:
        row = make_row(label)
        row["group_type"] = "residence" if label in {"Urban", "Rural"} else "wealth"
        equity_rows.append(row)
    national = pd.DataFrame([make_row("Total")])

    return pd.DataFrame(state_rows), pd.DataFrame(equity_rows), national


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    benchmarks, peer, summary = build_trends()
    states, equity, national = parse_dhs_rows()

    for antigen in ["DTP3", "MCV1"]:
        trend = benchmarks[benchmarks["antigen"] == antigen][
            ["Year", "nigeria", "africa_median", "gap_to_median", "africa_countries"]
        ].rename(columns={"Year": "year"})
        trend.to_csv(PROCESSED / f"trend_{antigen.lower()}.csv", index=False)

    peer.to_csv(PROCESSED / "peer_snapshot.csv", index=False)
    summary.to_csv(PROCESSED / "nigeria_summary.csv", index=False)
    states.to_csv(PROCESSED / "state_dhs.csv", index=False)
    equity.to_csv(PROCESSED / "equity_dhs.csv", index=False)
    national.to_csv(PROCESSED / "dhs_national.csv", index=False)

    for antigen in ["DTP3", "MCV1"]:
        current = summary[(summary["antigen"] == antigen) & (summary["year"] == 2025)].iloc[0]
        peer_current = peer[peer["antigen"] == antigen].set_index("Code").loc["NGA"]
        print(
            f"{antigen}: Nigeria {current['nigeria']:.1f}, "
            f"median {current['africa_median']:.1f}, "
            f"2019 change {peer_current['change_since_2019']:.1f}"
        )
    print(f"Parsed {len(states)} states and {len(equity)} equity groups")


if __name__ == "__main__":
    main()
