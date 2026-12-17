---
title: Top5 Answers
type: L2-brief
theme: cross-theme
week: 2026-W51
updated: 2026-12-17T04:00:00Z
sources: [co2-monitoring, conflict-events-ucdp, crude-oil-inventories, crypto-quotes, disease-outbreaks, displacement-flows, earthquakes, energy-prices, fuel-prices, natural-events, natural-gas-storage-eu, radiation-observations, thermal-escalations, wildfire-detections, world-bank-cpi, world-bank-gdp, world-bank-unemployment]
license: CC-BY-4.0
attribution: azimuth (HemySphere doctrine demonstrator) — see CREDITS.md for upstream sources
---

# Ask the World Data — azimuth's TOP5

> These are the five cross-source questions azimuth answers from **live** open data. A static feed (or a static OKF bundle) can store each channel; it cannot answer a question that crosses them. Every answer below connects **>=2 channels**, links **every factual claim to its L1 source note**, and names the **use-case** it serves. Regenerated each weekly cycle by `scripts/build_answers.py` — the *living* answer is the USP, not the format.

## Q1 — Is Europe's energy supply getting safer or more fragile right now?

> **Channels:** EU gas storage + US crude inventories + Energy prices · **Serves:** Energy / policy desk — a one-glance supply-health read across the physical balances and the price tape.

- **Verdict — the data leans fragile, not well-supplied.** Storage is drawing down — the physical buffer Europe leans on is shrinking, not filling, and US crude stocks drew down too; that is the fragile side of the read; azimuth states what the feeds show, not a safety call ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]])
- **EU gas storage is building** — 3,811 Bcf as of 2026-12-04, -23 Bcf week-on-week, extending the injection run to 3 straight weeks ([[natural-gas-storage-eu]])
- **US crude inventories drew down** -2 (EIA week of 2026-12-11) to 422 ([[crude-oil-inventories]])
- **Spot crude eased** this week — WTI $82.89/bbl (-2.9), Brent $93.49/bbl (-5.7) on the reported week-on-week change, so the price tape is not signalling scarcity ([[energy-prices]])

## Q2 — Did supply or demand move energy prices this week?

> **Channels:** US crude inventories + Energy prices · **Serves:** Economist / market analyst — separating a supply story from a demand story without a paywalled terminal.

- **Verdict — demand, not supply, set the tape.** Inventories tightened yet prices fell: the bearish price move overrode a bullish supply signal, so the week's driver was softer demand expectations, read straight off the two feeds ([[crude-oil-inventories]], [[energy-prices]])
- **Supply side:** US crude stocks tightened — -2 week of 2026-12-11. A draw normally argues for FIRMER prices ([[crude-oil-inventories]])
- **Price side:** WTI $82.89/bbl fell (-2.9 reported w/w) — the actual tape, against what the inventory draw implied ([[energy-prices]])

## Q3 — Did any major earthquake this week put energy infrastructure or population centres at risk?

> **Channels:** Geophysical + Energy supply · **Serves:** Risk & humanitarian desk — a fast, non-alarmist read of whether a seismic week actually touched the energy map.

- **Largest recorded event:** M5.7 Rat Islands, Aleutian Islands, Alaska — one of 32 events at or above M5 USGS logged this week ([[earthquakes]])
- **No observed reach into energy infrastructure.** The week's quakes cluster away from the physical energy-supply core (US crude inventories, EU gas storage) and from the fuel-reporting countries — the data shows seismicity and the energy balances did not intersect this week ([[earthquakes]], [[crude-oil-inventories]])
- azimuth reports what USGS RECORDED, never what may happen next — a sourced 'no significant overlap' is the honest, efficient answer when that is what the week's data shows ([[earthquakes]])

## Q4 — What is the single biggest shift in the world's open data this week — and what does it connect to?

> **Channels:** Energy + Climate signals · **Serves:** Journalist / newsroom editor — the lede plus its connective tissue, ranked by a transparent rule, not vibes.

- **Biggest move: Brent Crude Oil, -5.7% week-on-week** — the largest swing across the quantitative energy series this week ([[energy-prices]])
- **What it connects to:** the move sits inside the inventories-vs-price loop — US crude drew down while spot prices eased, so the headline swing reflects demand-side repricing rippling from the spot tape into the physical balances and on to pump prices ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]])
- **The slow-moving record:** atmospheric CO2 stands at 430.52 ppm (Mauna Loa, 2.84 ppm/yr) — not a weekly 'shift' but the baseline every energy story is told against; the demonstrator flags it as a different time-scale, not the week's headline ([[co2-monitoring]])

## Q5 — Show me everything that connects a given region or commodity across the data.

> **Channels:** Energy supply + Geophysical + Climate signals · **Serves:** Researcher / analyst — the cross-channel graph for one subject, every edge clickable to its L1 note.

- **Commodity spine — crude oil ties three feeds together:** the physical balance (-2 EIA stocks, 2026-12-11); the spot price (WTI $82.89/bbl); the pump (downstream fuel-price panel). One commodity, traced from the ground to the pump across separate L1 feeds ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]])
- **Papua New Guinea** surfaces under 4 channels this week (conflict-watch + Energy supply + Geophysical + humanitarian) — a co-occurrence in the open data, reported as a link, not a cause ([[conflict-events-ucdp]], [[crude-oil-inventories]], [[displacement-flows]], [[earthquakes]], [[energy-prices]], [[fuel-prices]], [[natural-gas-storage-eu]])
- **United Kingdom** surfaces under 4 channels this week (Energy supply + humanitarian + macro-markets + public-health) — a co-occurrence in the open data, reported as a link, not a cause ([[crude-oil-inventories]], [[crypto-quotes]], [[disease-outbreaks]], [[displacement-flows]], [[energy-prices]], [[fuel-prices]], [[natural-gas-storage-eu]], [[world-bank-cpi]], [[world-bank-gdp]], [[world-bank-unemployment]])
- **United States** surfaces under 6 channels this week (conflict-watch + Energy supply + environmental-hazards + humanitarian + macro-markets + public-health) — a co-occurrence in the open data, reported as a link, not a cause ([[conflict-events-ucdp]], [[crude-oil-inventories]], [[crypto-quotes]], [[disease-outbreaks]], [[displacement-flows]], [[energy-prices]], [[fuel-prices]], [[natural-events]], [[natural-gas-storage-eu]], [[radiation-observations]], [[thermal-escalations]], [[wildfire-detections]], [[world-bank-cpi]], [[world-bank-gdp]], [[world-bank-unemployment]])
- **Netherlands** surfaces under 2 channels this week (Energy supply + humanitarian) — a co-occurrence in the open data, reported as a link, not a cause ([[crude-oil-inventories]], [[displacement-flows]], [[energy-prices]], [[fuel-prices]], [[natural-gas-storage-eu]])

## How these answers are made

> Generated deterministically by `synthesis/answers.py` from the live L1 bundle (the latest dated note per editorially-clean source key — held themes excluded). Numbers are read straight from the source notes; nothing is invented. Re-run after any ingest and the answers refresh in place. This is the living-system layer a static format cannot produce.

## Changelog

- 2026-06-24 — regenerated TOP5 demonstrator answers from the 2026-06-24 live bundle (2026-W26); 5 cross-channel answers, every claim L1-sourced.
- 2026-06-25 — regenerated TOP5 demonstrator answers from the 2026-06-25 live bundle (2026-W26); 5 cross-channel answers, every claim L1-sourced.
- 2026-06-26 — regenerated TOP5 demonstrator answers from the 2026-06-26 live bundle (2026-W26); 5 cross-channel answers, every claim L1-sourced.
- 2026-06-30 — regenerated TOP5 demonstrator answers from the 2026-06-30 live bundle (2026-W27); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-02 — regenerated TOP5 demonstrator answers from the 2026-07-02 live bundle (2026-W27); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-15 — regenerated TOP5 demonstrator answers from the 2026-07-15 live bundle (2026-W29); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-17 — regenerated TOP5 demonstrator answers from the 2026-07-17 live bundle (2026-W29); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-18 — regenerated TOP5 demonstrator answers from the 2026-07-18 live bundle (2026-W29); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-20 — regenerated TOP5 demonstrator answers from the 2026-07-20 live bundle (2026-W30); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-21 — regenerated TOP5 demonstrator answers from the 2026-07-21 live bundle (2026-W30); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-23 — regenerated TOP5 demonstrator answers from the 2026-07-23 live bundle (2026-W30); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-24 — regenerated TOP5 demonstrator answers from the 2026-07-24 live bundle (2026-W30); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-25 — regenerated TOP5 demonstrator answers from the 2026-07-25 live bundle (2026-W30); 5 cross-channel answers, every claim L1-sourced.
- 2026-07-30 — regenerated TOP5 demonstrator answers from the 2026-07-30 live bundle (2026-W31); 5 cross-channel answers, every claim L1-sourced.
- 2026-08-01 — regenerated TOP5 demonstrator answers from the 2026-08-01 live bundle (2026-W31); 5 cross-channel answers, every claim L1-sourced.
- 2026-08-17 — regenerated TOP5 demonstrator answers from the 2026-08-17 live bundle (2026-W34); 5 cross-channel answers, every claim L1-sourced.
- 2026-08-20 — regenerated TOP5 demonstrator answers from the 2026-08-20 live bundle (2026-W34); 5 cross-channel answers, every claim L1-sourced.
- 2026-08-31 — regenerated TOP5 demonstrator answers from the 2026-08-31 live bundle (2026-W36); 5 cross-channel answers, every claim L1-sourced.
- 2026-09-01 — regenerated TOP5 demonstrator answers from the 2026-09-01 live bundle (2026-W36); 5 cross-channel answers, every claim L1-sourced.
- 2026-09-22 — regenerated TOP5 demonstrator answers from the 2026-09-22 live bundle (2026-W39); 5 cross-channel answers, every claim L1-sourced.
- 2026-09-24 — regenerated TOP5 demonstrator answers from the 2026-09-24 live bundle (2026-W39); 5 cross-channel answers, every claim L1-sourced.
- 2026-09-27 — regenerated TOP5 demonstrator answers from the 2026-09-27 live bundle (2026-W39); 5 cross-channel answers, every claim L1-sourced.
- 2026-09-29 — regenerated TOP5 demonstrator answers from the 2026-09-29 live bundle (2026-W40); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-01 — regenerated TOP5 demonstrator answers from the 2026-10-01 live bundle (2026-W40); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-03 — regenerated TOP5 demonstrator answers from the 2026-10-03 live bundle (2026-W40); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-04 — regenerated TOP5 demonstrator answers from the 2026-10-04 live bundle (2026-W40); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-06 — regenerated TOP5 demonstrator answers from the 2026-10-06 live bundle (2026-W41); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-08 — regenerated TOP5 demonstrator answers from the 2026-10-08 live bundle (2026-W41); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-11 — regenerated TOP5 demonstrator answers from the 2026-10-11 live bundle (2026-W41); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-13 — regenerated TOP5 demonstrator answers from the 2026-10-13 live bundle (2026-W42); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-15 — regenerated TOP5 demonstrator answers from the 2026-10-15 live bundle (2026-W42); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-22 — regenerated TOP5 demonstrator answers from the 2026-10-22 live bundle (2026-W43); 5 cross-channel answers, every claim L1-sourced.
- 2026-10-29 — regenerated TOP5 demonstrator answers from the 2026-10-29 live bundle (2026-W44); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-01 — regenerated TOP5 demonstrator answers from the 2026-11-01 live bundle (2026-W44); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-05 — regenerated TOP5 demonstrator answers from the 2026-11-05 live bundle (2026-W45); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-08 — regenerated TOP5 demonstrator answers from the 2026-11-08 live bundle (2026-W45); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-12 — regenerated TOP5 demonstrator answers from the 2026-11-12 live bundle (2026-W46); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-15 — regenerated TOP5 demonstrator answers from the 2026-11-15 live bundle (2026-W46); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-19 — regenerated TOP5 demonstrator answers from the 2026-11-19 live bundle (2026-W47); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-22 — regenerated TOP5 demonstrator answers from the 2026-11-22 live bundle (2026-W47); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-26 — regenerated TOP5 demonstrator answers from the 2026-11-26 live bundle (2026-W48); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-29 — regenerated TOP5 demonstrator answers from the 2026-11-29 live bundle (2026-W48); 5 cross-channel answers, every claim L1-sourced.
- 2026-11-30 — regenerated TOP5 demonstrator answers from the 2026-11-30 live bundle (2026-W49); 5 cross-channel answers, every claim L1-sourced.
- 2026-12-03 — regenerated TOP5 demonstrator answers from the 2026-12-03 live bundle (2026-W49); 5 cross-channel answers, every claim L1-sourced.
- 2026-12-06 — regenerated TOP5 demonstrator answers from the 2026-12-06 live bundle (2026-W49); 5 cross-channel answers, every claim L1-sourced.
- 2026-12-10 — regenerated TOP5 demonstrator answers from the 2026-12-10 live bundle (2026-W50); 5 cross-channel answers, every claim L1-sourced.
- 2026-12-13 — regenerated TOP5 demonstrator answers from the 2026-12-13 live bundle (2026-W50); 5 cross-channel answers, every claim L1-sourced.
- 2026-12-17 — regenerated TOP5 demonstrator answers from the 2026-12-17 live bundle (2026-W51); 5 cross-channel answers, every claim L1-sourced.
