from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"

plt.rcParams.update(
    {
        "font.family": "Segoe UI",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titleweight": "bold",
        "figure.facecolor": "#ffffff",
        "axes.facecolor": "#ffffff",
    }
)


def save_figure(fig: plt.Figure, name: str) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def trend_line(frame: pd.DataFrame, antigen: str, name: str) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(frame["year"], frame["africa_median"], color="#94a3b8", linewidth=2, label="African median")
    ax.plot(frame["year"], frame["nigeria"], color="#1d4ed8", linewidth=2.8, label="Nigeria")
    ax.fill_between(
        frame["year"],
        frame["nigeria"],
        frame["africa_median"],
        where=frame["nigeria"] <= frame["africa_median"],
        color="#f97316",
        alpha=0.14,
        label="Nigeria below median",
    )
    ax.set_title(f"{antigen} coverage: Nigeria vs African median")
    ax.set_xlabel("Year")
    ax.set_ylabel("Coverage (%)")
    ax.set_ylim(0, 100)
    ax.grid(alpha=0.2)
    ax.legend(frameon=False, loc="lower right")
    fig.text(0.01, 0.02, "Source: WHO/UNICEF WUENIC via Our World in Data.", fontsize=8, color="#666666")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save_figure(fig, name)


def stagnation(peer: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 7), sharex=True)
    for ax, antigen in zip(axes, ["DTP3", "MCV1"]):
        subset = peer[peer["antigen"] == antigen]
        bottom = subset.nsmallest(8, "change_since_2019").copy()
        nigeria = subset[subset["Code"] == "NGA"]
        if not bottom["Code"].eq("NGA").any():
            bottom = pd.concat([bottom, nigeria])
        bottom = bottom.sort_values("change_since_2019")
        colors = [
            "#1d4ed8" if code == "NGA" else ("#dc2626" if value < 0 else "#047857")
            for code, value in zip(bottom["Code"], bottom["change_since_2019"])
        ]
        ax.barh(bottom["Entity"], bottom["change_since_2019"], color=colors)
        ax.axvline(0, color="#334155", linewidth=0.8)
        ax.set_title(f"{antigen}: change since 2019")
        ax.set_xlabel("Percentage points")
        ax.tick_params(axis="y", labelsize=8)
        ax.grid(axis="x", alpha=0.2)
    fig.suptitle("African countries with the weakest improvement since 2019", fontsize=14, fontweight="bold")
    fig.text(0.01, 0.02, "Nigeria is shown in blue even when outside the bottom eight. Source: WHO/UNICEF WUENIC.", fontsize=8, color="#666666")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    save_figure(fig, "stagnation.png")


def state_map(states: pd.DataFrame, column: str, title: str, name: str) -> None:
    boundaries = gpd.read_file(RAW / "nigeria_adm1.geojson").copy()
    boundaries["state"] = boundaries["shapeName"].replace(
        {"Abuja Federal Capital Territory": "Federal Capital Territory"}
    )
    merged = boundaries.merge(states, on="state", how="left")
    fig, ax = plt.subplots(figsize=(10, 8))
    merged.plot(
        column=column,
        cmap="YlGnBu",
        vmin=0,
        vmax=100,
        linewidth=0.25,
        edgecolor="#ffffff",
        legend=True,
        legend_kwds={"label": "Coverage (%)", "shrink": 0.68, "pad": 0.02},
        missing_kwds={"color": "#e2e8f0", "label": "No data"},
        ax=ax,
    )
    ax.set_title(title, fontsize=15, pad=14)
    ax.axis("off")
    fig.text(0.01, 0.02, "Source: Nigeria DHS 2023–24, children age 12–23 months.", fontsize=8, color="#666666")
    save_figure(fig, name)


def equity_bars(equity: pd.DataFrame, group_type: str, name: str, title: str) -> None:
    frame = equity[equity["group_type"] == group_type].copy()
    if group_type == "wealth":
        order = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
    else:
        order = ["Rural", "Urban"]
    frame["order"] = frame["label"].map({label: index for index, label in enumerate(order)})
    frame = frame.sort_values("order")
    x = range(len(frame))
    width = 0.26
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([i - width for i in x], frame["dtp3"], width, label="DTP3", color="#1d4ed8")
    ax.bar(list(x), frame["measles"], width, label="Measles", color="#0ea5e9")
    ax.bar([i + width for i in x], frame["fully_basic"], width, label="Fully vaccinated", color="#f59e0b")
    ax.set_xticks(list(x))
    ax.set_xticklabels(frame["label"])
    ax.set_title(title, fontsize=14, pad=12)
    ax.set_ylabel("Coverage (%)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(frameon=False)
    fig.text(0.01, 0.02, "Source: Nigeria DHS 2023–24, children age 12–23 months.", fontsize=8, color="#666666")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save_figure(fig, name)


def main() -> None:
    trend_dtp3 = pd.read_csv(PROCESSED / "trend_dtp3.csv")
    trend_mcv1 = pd.read_csv(PROCESSED / "trend_mcv1.csv")
    peer = pd.read_csv(PROCESSED / "peer_snapshot.csv")
    states = pd.read_csv(PROCESSED / "state_dhs.csv")
    equity = pd.read_csv(PROCESSED / "equity_dhs.csv")

    trend_line(trend_dtp3, "DTP3", "dtp3_trend.png")
    trend_line(trend_mcv1, "MCV1", "mcv1_trend.png")
    stagnation(peer)
    state_map(states, "dtp3", "DTP3 coverage by state", "state_dtp3_map.png")
    state_map(states, "fully_basic", "Fully vaccinated with basic antigens by state", "state_fully_map.png")
    equity_bars(equity, "wealth", "equity_wealth.png", "Coverage by wealth quintile")
    equity_bars(equity, "residence", "equity_residence.png", "Coverage by residence")
    print("Wrote seven figures to reports/figures")


if __name__ == "__main__":
    main()
