from __future__ import annotations

from html import escape
from pathlib import Path
from shutil import copy2
from string import Template

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"
DASHBOARD = ROOT / "dashboard"
DOCS = ROOT / "docs"

CHARTS = [
    "dtp3_trend.png",
    "mcv1_trend.png",
    "stagnation.png",
    "state_dtp3_map.png",
    "state_fully_map.png",
    "equity_wealth.png",
    "equity_residence.png",
]

STYLES = """* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: Segoe UI, Arial, sans-serif;
  color: #18243a;
  background: #f5f7fb;
}
a { color: inherit; text-decoration: none; }
.topbar {
  background: #101a35;
  color: #ffffff;
}
.topbar-inner {
  max-width: 1260px;
  margin: 0 auto;
  padding: 13px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}
.brand { display: flex; align-items: center; gap: 12px; }
.mark {
  width: 34px;
  height: 34px;
  display: grid;
  place-items: center;
  border-radius: 9px;
  background: #fbbf24;
  color: #101a35;
  font-weight: 900;
  font-size: 12px;
}
.brand strong { display: block; font-size: 14px; letter-spacing: .01em; }
.brand small { display: block; color: #aab6d3; font-size: 10px; margin-top: 2px; }
nav { display: flex; gap: 22px; font-size: 11px; font-weight: 700; color: #c7d1e8; }
nav a:hover { color: #fbbf24; }
.shell { max-width: 1260px; margin: 0 auto; padding: 22px 24px 42px; }
.hero {
  background: #ffffff;
  border: 1px solid #dfe5f0;
  border-radius: 20px;
  padding: 28px 30px;
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(340px, .9fr);
  gap: 28px;
  box-shadow: 0 14px 36px rgba(16, 26, 53, .08);
}
.kicker {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #9a3412;
  background: #fff7ed;
  border: 1px solid #fed7aa;
  border-radius: 999px;
  padding: 6px 11px;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: .1em;
  text-transform: uppercase;
}
.hero h1 { margin: 14px 0 8px; font-size: clamp(26px, 3.3vw, 40px); line-height: 1.08; letter-spacing: -.02em; }
.hero p { margin: 0; color: #5b6780; font-size: 14px; line-height: 1.65; max-width: 660px; }
.gap-board { display: grid; gap: 12px; }
.gap-row {
  border: 1px solid #e2e8f3;
  border-radius: 14px;
  padding: 15px 16px;
  background: #fbfcff;
}
.gap-top { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 11px; }
.gap-top span { color: #5b6780; font-size: 10px; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; }
.gap-top strong { font-size: 22px; color: #b91c1c; }
.track { height: 8px; background: #e2e8f3; border-radius: 999px; overflow: hidden; }
.fill { height: 100%; background: #fbbf24; border-radius: 999px; }
.gap-note { color: #7b879d; font-size: 10px; margin-top: 7px; }
.scorecard {
  margin-top: 16px;
  background: #101a35;
  color: #ffffff;
  border-radius: 18px;
  padding: 6px 24px;
  box-shadow: 0 14px 36px rgba(16, 26, 53, .14);
}
.score-row {
  display: grid;
  grid-template-columns: 1.25fr repeat(4, minmax(0, 1fr));
  gap: 14px;
  align-items: center;
  padding: 14px 0;
  border-bottom: 1px solid rgba(255,255,255,.12);
}
.score-row:last-child { border-bottom: 0; }
.score-row.header { color: #93a4c8; font-size: 9px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; padding: 12px 0; }
.score-row strong { font-size: 17px; }
.score-row.cap { font-weight: 800; color: #fbbf24; }
.section { margin-top: 24px; }
.section-head { display: flex; align-items: flex-end; justify-content: space-between; gap: 20px; margin-bottom: 12px; }
.section-head h2 { margin: 0; font-size: 18px; letter-spacing: -.01em; }
.section-head p { margin: 4px 0 0; color: #6b7690; font-size: 12px; }
.pill {
  padding: 5px 10px;
  border-radius: 999px;
  background: #e8edf8;
  color: #334166;
  font-size: 9px;
  font-weight: 800;
  letter-spacing: .1em;
  text-transform: uppercase;
}
.duo { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.card {
  background: #ffffff;
  border: 1px solid #dfe5f0;
  border-radius: 16px;
  padding: 18px;
  box-shadow: 0 8px 24px rgba(16, 26, 53, .05);
}
.card h3 { margin: 0; font-size: 14px; }
.card p { color: #6b7690; font-size: 11px; line-height: 1.6; }
.chart-frame { margin-top: 12px; background: #fbfcff; border: 1px solid #eef2f8; border-radius: 12px; padding: 8px; }
.chart-frame img { display: block; width: 100%; max-height: 390px; object-fit: contain; border-radius: 8px; }
.wide img { max-height: 470px; }
.callout {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-top: 14px;
}
.callout article { border-left: 4px solid #fbbf24; }
.callout strong { display: block; margin: 8px 0 4px; font-size: 23px; color: #b45309; }
.callout small { color: #6b7690; font-size: 10px; }
.state-layout { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(290px, .6fr); gap: 16px; }
.side-stack { display: grid; gap: 16px; }
.rank-list { list-style: none; margin: 10px 0 0; padding: 0; }
.rank-list li { display: flex; justify-content: space-between; gap: 10px; padding: 7px 0; border-bottom: 1px solid #e8ecf5; font-size: 11px; }
.rank-list li:last-child { border-bottom: 0; }
.rank-list strong { color: #b91c1c; }
.rank-list.high strong { color: #047857; }
.warn {
  background: #fff7ed;
  border: 1px solid #fed7aa;
  color: #7c2d12;
  border-radius: 12px;
  padding: 13px 14px;
  font-size: 11px;
  line-height: 1.6;
}
.method-grid { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); gap: 16px; }
.method-list { margin: 10px 0 0; padding-left: 18px; color: #5b6780; font-size: 11px; line-height: 1.75; }
footer { margin-top: 22px; padding: 15px 2px 0; border-top: 1px solid #dfe5f0; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px; color: #6b7690; font-size: 10px; }
@media (max-width: 980px) {
  .hero, .state-layout, .method-grid { grid-template-columns: 1fr; }
  .score-row { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .score-row.header { display: none; }
}
@media (max-width: 740px) {
  nav { display: none; }
  .duo, .callout { grid-template-columns: 1fr; }
  .score-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .shell, .topbar-inner { padding-left: 14px; padding-right: 14px; }
  .hero { padding: 22px; }
}
"""


def percent(value: float) -> str:
    return f"{value:.1f}%"


def signed(value: float) -> str:
    return f"{value:+.1f}"


def rank_rows(frame: pd.DataFrame, ascending: bool) -> str:
    ordered = frame.sort_values("dtp3", ascending=ascending).head(5)
    return "".join(
        "<li><span>{state}</span><strong>{value:.1f}%</strong></li>".format(
            state=escape(str(row["state"])),
            value=float(row["dtp3"]),
        )
        for _, row in ordered.iterrows()
    )


def main() -> None:
    DASHBOARD.mkdir(exist_ok=True)
    DOCS.mkdir(exist_ok=True)
    (DASHBOARD / "dashboard.css").write_text(STYLES, encoding="utf-8")
    (DOCS / "dashboard.css").write_text(STYLES, encoding="utf-8")

    summary = pd.read_csv(PROCESSED / "nigeria_summary.csv")
    peer = pd.read_csv(PROCESSED / "peer_snapshot.csv")
    states = pd.read_csv(PROCESSED / "state_dhs.csv")
    equity = pd.read_csv(PROCESSED / "equity_dhs.csv")
    national = pd.read_csv(PROCESSED / "dhs_national.csv").iloc[0]

    latest = summary[summary["year"] == 2025].set_index("antigen")
    nigeria_peer = peer[peer["Code"] == "NGA"].set_index("antigen")
    dtp3 = latest.loc["DTP3"]
    mcv1 = latest.loc["MCV1"]
    dtp3_change = float(nigeria_peer.loc["DTP3", "change_since_2019"])
    mcv1_change = float(nigeria_peer.loc["MCV1", "change_since_2019"])

    dtp3_ranked = (
        peer[peer["antigen"] == "DTP3"]
        .sort_values("coverage_2025", ascending=False)
        .reset_index(drop=True)
    )
    dtp3_rank = int(dtp3_ranked.index[dtp3_ranked["Code"].eq("NGA")][0] + 1)
    peer_total = int(dtp3_ranked["Code"].nunique())

    wealth = equity[equity["group_type"] == "wealth"].set_index("label")
    residence = equity[equity["group_type"] == "residence"].set_index("label")
    wealth_gap = float(wealth.loc["Highest", "dtp3"] - wealth.loc["Lowest", "dtp3"])
    residence_gap = float(residence.loc["Urban", "dtp3"] - residence.loc["Rural", "dtp3"])
    dhs_wuenic_gap = float(dtp3["nigeria"] - national["dtp3"])

    low_state = states.nsmallest(1, "dtp3").iloc[0]
    high_state = states.nlargest(1, "dtp3").iloc[0]
    low_fully = states.nsmallest(1, "fully_basic").iloc[0]

    score_rows = [
        ("DTP3", percent(float(dtp3["nigeria"])), percent(float(dtp3["africa_median"])),
         signed(float(dtp3["gap_to_median"])), signed(dtp3_change)),
        ("MCV1", percent(float(mcv1["nigeria"])), percent(float(mcv1["africa_median"])),
         signed(float(mcv1["gap_to_median"])), signed(mcv1_change)),
    ]
    score_html = "".join(
        "<div class='score-row'><strong class='cap'>{name}</strong><strong>{value}</strong><strong>{median}</strong><strong>{gap}</strong><strong>{change}</strong></div>".format(
            name=escape(name), value=value, median=median, gap=gap, change=change
        )
        for name, value, median, gap, change in score_rows
    )

    for chart in CHARTS:
        copy2(FIGURES / chart, DASHBOARD / chart)
        copy2(FIGURES / chart, DOCS / chart)

    html = Template(
        """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Immunization Coverage: Nigeria vs Africa</title>
<link rel="stylesheet" href="dashboard.css">
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <span class="mark">IC</span>
      <div><strong>Immunization Coverage</strong><small>Nigeria · Africa peers · 2025 estimates</small></div>
    </div>
    <nav>
      <a href="#benchmark">Benchmark</a>
      <a href="#trends">Trends</a>
      <a href="#states">States</a>
      <a href="#equity">Equity</a>
      <a href="#method">Method</a>
    </nav>
  </div>
</header>

<div class="shell">
  <section class="hero">
    <div>
      <span class="kicker">Coverage ledger</span>
      <h1>Immunization Coverage: Nigeria vs Africa</h1>
      <p>Nigeria's national DTP3 and measles estimates remain well below the African country median. The survey view shows that the national average hides a large gap between states and between wealth groups.</p>
    </div>
    <div class="gap-board">
      <div class="gap-row">
        <div class="gap-top"><span>DTP3 gap to African median</span><strong>$dtp3_gap</strong></div>
        <div class="track"><div class="fill" style="width: 84%"></div></div>
        <div class="gap-note">$dtp3_detail</div>
      </div>
      <div class="gap-row">
        <div class="gap-top"><span>MCV1 gap to African median</span><strong>$mcv1_gap</strong></div>
        <div class="track"><div class="fill" style="width: 92%"></div></div>
        <div class="gap-note">$mcv1_detail</div>
      </div>
    </div>
  </section>

  <section class="scorecard" id="benchmark">
    <div class="score-row header"><span>Antigen</span><span>Nigeria 2025</span><span>African median</span><span>Gap</span><span>Since 2019</span></div>
    $score_rows
  </section>

  <section class="section" id="trends">
    <div class="section-head">
      <div><h2>National trends</h2><p>Nigeria against the unweighted median of African countries with estimates in each year.</p></div>
      <span class="pill">WUENIC</span>
    </div>
    <div class="duo">
      <article class="card"><h3>DTP3</h3><p>Third dose of diphtheria-tetanus-pertussis vaccine.</p><div class="chart-frame"><img src="dtp3_trend.png" alt="DTP3 trend line"></div></article>
      <article class="card"><h3>Measles, first dose</h3><p>MCV1 routine coverage among children in the target age range.</p><div class="chart-frame"><img src="mcv1_trend.png" alt="Measles first dose trend line"></div></article>
    </div>
    <article class="card" style="margin-top:16px">
      <h3>Where improvement has stalled</h3>
      <p>Change from 2019 to 2025. Nigeria is highlighted in blue among the weakest movers.</p>
      <div class="chart-frame wide"><img src="stagnation.png" alt="Change in coverage since 2019"></div>
    </article>
  </section>

  <section class="section" id="states">
    <div class="section-head">
      <div><h2>State-level survey view</h2><p>DHS 2023–24 estimates for children age 12–23 months.</p></div>
      <span class="pill">DHS</span>
    </div>
    <div class="state-layout">
      <div class="duo">
        <article class="card"><h3>DTP3 by state</h3><p>$dtp3_range</p><div class="chart-frame"><img src="state_dtp3_map.png" alt="DTP3 coverage by state"></div></article>
        <article class="card"><h3>Fully vaccinated by state</h3><p>$fully_range</p><div class="chart-frame"><img src="state_fully_map.png" alt="Fully vaccinated coverage by state"></div></article>
      </div>
      <aside class="side-stack">
        <article class="card"><h3>Lowest DTP3 states</h3><ol class="rank-list">$low_states</ol></article>
        <article class="card"><h3>Highest DTP3 states</h3><ol class="rank-list high">$high_states</ol></article>
        <div class="warn">$comparison_note</div>
      </aside>
    </div>
  </section>

  <section class="section" id="equity">
    <div class="section-head">
      <div><h2>Equity view</h2><p>The same DHS sample split by wealth quintile and place of residence.</p></div>
      <span class="pill">DHS</span>
    </div>
    <div class="duo">
      <article class="card"><h3>Wealth quintile</h3><p>DTP3 coverage rises from $lowest_dtp3 in the lowest quintile to $highest_dtp3 in the highest.</p><div class="chart-frame"><img src="equity_wealth.png" alt="Coverage by wealth quintile"></div></article>
      <article class="card"><h3>Urban and rural</h3><p>Urban children are $residence_gap points above rural children on DTP3.</p><div class="chart-frame"><img src="equity_residence.png" alt="Coverage by residence"></div></article>
    </div>
    <div class="callout">
      <article class="card"><span>Wealth gap, DTP3</span><strong>$wealth_gap</strong><small>percentage points between lowest and highest quintile</small></article>
      <article class="card"><span>Residence gap, DTP3</span><strong>$residence_gap</strong><small>percentage points between urban and rural children</small></article>
      <article class="card"><span>National rank</span><strong>$dtp3_rank</strong><small>of $peer_total African countries by 2025 DTP3 estimate</small></article>
    </div>
  </section>

  <section class="section" id="method">
    <div class="section-head">
      <div><h2>Method and limits</h2><p>Two data systems, kept separate on purpose.</p></div>
      <span class="pill">Care</span>
    </div>
    <div class="method-grid">
      <article class="card"><h3>How to read this</h3><ul class="method-list">
        <li>National trend charts use WHO/UNICEF WUENIC estimates only.</li>
        <li>State and equity charts use the Nigeria DHS 2023–24 household survey only.</li>
        <li>The African peer median is unweighted across African countries with a value in each year.</li>
        <li>Stagnation is defined as no increase in coverage between 2019 and 2025.</li>
        <li>DHS status can come from a card or maternal recall, so it is not a direct administrative count.</li>
      </ul></article>
      <article class="card"><h3>Comparability note</h3><div class="warn">WUENIC puts 2025 DTP3 at $dtp3_value, while the 2023–24 DHS reports $dhs_dtp3 for children age 12–23 months. The $dhs_wuenic_gap point difference reflects different methods, denominators and reference periods, not a data error.</div>
      <p style="margin-top:12px">Small DHS state samples are shown in parentheses in the source report and should be read with care.</p></article>
    </div>
  </section>

  <footer>
    <span>Sources: WHO/UNICEF WUENIC via Our World in Data; Nigeria DHS 2023–24 Key Indicators; geoBoundaries Nigeria ADM1.</span>
    <span>National estimates and household survey results are shown separately.</span>
  </footer>
</div>
</body>
</html>
"""
    ).substitute(
        dtp3_gap=f"{float(dtp3['gap_to_median']):+.1f} pp",
        mcv1_gap=f"{float(mcv1['gap_to_median']):+.1f} pp",
        dtp3_detail=f"{percent(float(dtp3['nigeria']))} vs {percent(float(dtp3['africa_median']))} African median",
        mcv1_detail=f"{percent(float(mcv1['nigeria']))} vs {percent(float(mcv1['africa_median']))} African median",
        score_rows=score_html,
        dtp3_range=f"from {float(low_state['dtp3']):.1f}% in {low_state['state']} to {float(high_state['dtp3']):.1f}% in {high_state['state']}",
        fully_range=f"lowest in {low_fully['state']} at {float(low_fully['fully_basic']):.1f}%",
        low_states=rank_rows(states, True),
        high_states=rank_rows(states, False),
        comparison_note=escape(
            f"WUENIC estimates {float(dtp3['nigeria']):.1f}% national DTP3 in 2025; DHS reports {float(national['dtp3']):.1f}% for children age 12–23 months. Keep the two systems separate."
        ),
        lowest_dtp3=percent(float(wealth.loc["Lowest", "dtp3"])),
        highest_dtp3=percent(float(wealth.loc["Highest", "dtp3"])),
        residence_gap=f"{residence_gap:.1f}",
        wealth_gap=f"{wealth_gap:.1f}",
        dtp3_rank=str(dtp3_rank),
        peer_total=str(peer_total),
        dtp3_value=percent(float(dtp3["nigeria"])),
        dhs_dtp3=percent(float(national["dtp3"])),
        dhs_wuenic_gap=f"{dhs_wuenic_gap:.1f}",
    )

    (DASHBOARD / "index.html").write_text(html, encoding="utf-8")
    (DOCS / "dashboard.html").write_text(html, encoding="utf-8")
    (DOCS / "index.html").write_text(html, encoding="utf-8")
    print("Wrote dashboard to dashboard/index.html, docs/dashboard.html and docs/index.html")


if __name__ == "__main__":
    main()
