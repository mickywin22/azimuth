---
title: Energy Supply Weekly
type: L2-brief
theme: energy-supply
week: 2026-W51
updated: 2026-12-17T00:00:00Z
sources: [natural-gas-storage-eu, crude-oil-inventories, fuel-prices, energy-prices]
license: CC-BY-4.0
attribution: azimuth (HemySphere doctrine demonstrator) — see CREDITS.md for upstream sources
---

# Energy Supply Weekly

> Synthesised from the week's L1 source notes under `../01 Sources/`. The `azimuth-curator`
> fleet role evolves this single note in place each week — it deepens this brief and appends
> a dated `## Changelog` line rather than forking a new file. Every claim links to the L1
> note it rests on. (The 2026-12-15, 2026-12-16 and 2026-12-17 pulls, read against 2026-12-13 — there is no
> 2026-12-14 pull — were **new weekly prints for crude and spot prices plus a refreshed road-fuel panel**, with gas
> storage unchanged. US crude **fell to 422.481 million barrels** for the week ending 2026-12-11 (−2.07 Mb, the first
> draw after five builds, from 424.555 Mb). Spot crude moved to the 2026-12-11 price week: **Brent $93.49/barrel
> (−5.7% w/w, from $99.13)** and **WTI $82.89/barrel (−2.9% w/w, from $85.35)**, so the spread narrowed to ~$10.60
> (was ~$13.78). Both first appeared on the 12-17 pull; the 12-15 and 12-16 pulls still carried the 12-04 week. The
> road-fuel panel advanced to a **2026-12-15 fetch** (was 2026-12-08), first seen on the 12-16 pull, now **50
> countries** with German diesel **€2.101/L (−1.00% w/w)**. EU gas storage **held at 3,811 Bcf** for the week ending
> 2026-12-04 on all three pulls ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]],
> [[fuel-prices]]).)

## This week at a glance

- EU gas storage **held at 3,811 Bcf** for the week ending 2026-12-04 (−23 Bcf w/w, from 3,834 Bcf) — the
  **third consecutive draw**; the 12-15, 12-16 and 12-17 pulls carry exactly the 12-13 rows, with no 12-11 week yet
  ([[natural-gas-storage-eu]]).
- US crude inventories **fell to 422.481 million barrels** for the week ending 2026-12-11 (−2.074 Mb w/w, from
  424.555 Mb) — the **first draw after five straight builds**, first seen on the 12-17 pull
  ([[crude-oil-inventories]]).
- Spot crude **moved to the 2026-12-11 price week** — **Brent $93.49/barrel (−5.7% w/w)**, **WTI $82.89/barrel
  (−2.9% w/w)**, `stale: false`, first seen on the 12-17 pull; the Brent–WTI spread is ~$10.60, down from ~$13.78
  ([[energy-prices]]).
- The road-fuel panel **refreshed**: fetched 2026-12-15 (was 2026-12-08), **50 countries** (was 48; Zimbabwe and
  Thailand are new) on **12 of 13** sources (failing source still Spain-Minetur), German diesel **€2.101/L**, E5
  **€1.933/L**, **Norway** priciest and **Qatar** cheapest on both fuels — first seen on the 12-16 pull and
  value-identical on 12-17 ([[fuel-prices]]).

## Storage and inventories

- EU gas storage **held at 3,811 Bcf** for the week ending 2026-12-04 (−23 Bcf w/w, from 3,834 Bcf for 11-27) —
  the **third straight draw** after the 11-13 peak of 3,882 Bcf (−71 Bcf from that peak across three weeks). The
  eight-week window still runs 2026-10-16 → 2026-12-04, +167 Bcf across the span from 3,644 Bcf. The 12-15, 12-16 and
  12-17 pulls carried the same eight rows as 12-13, so the feed has shown 2026-12-04 as its latest week on every
  pull since 12-10 ([[natural-gas-storage-eu]]).
- US crude inventories **fell to 422.481 million barrels** for the week ending 2026-12-11 (−2.074 Mb w/w) after
  five builds: +2.36 Mb (12-04), +3.29 Mb (11-27), +1.11 Mb (11-20), +3.38 Mb (11-13) and +4.66 Mb (11-06). Stocks
  remain +11.86 Mb above the 410.625 Mb recorded for 10-23, now the oldest row (10-16 at 412.517 Mb rolled off the
  eight-week window), and 12-04's 424.555 Mb remains the highest row in the window ([[crude-oil-inventories]]).
- The two stockpiles **now report different weeks**: crude is on 2026-12-11 (−2.07 Mb) while gas is still on
  2026-12-04 (−23 Bcf). Through the 12-16 pull both sat on 12-04 and diverged in sign (gas −23 Bcf, crude +2.36 Mb);
  on the 12-17 pull the crude week alone advanced ([[natural-gas-storage-eu]], [[crude-oil-inventories]]).

## Prices

- The two crude benchmarks **moved to the 2026-12-11 price week** — **Brent $93.49/barrel (−5.7% w/w, from
  $99.13)** and **WTI $82.89/barrel (−2.9% w/w, from $85.35)**. Both rows carry `priceSource: EIA`,
  `priceBasis: spot`, `frequency: weekly` and `stale: false`; `priceAt` advanced from 2026-12-04 to 2026-12-11 on
  the 12-17 pull (the 12-15 and 12-16 pulls still showed 12-04) ([[energy-prices]]).
- The **Brent–WTI spread narrowed to ~$10.60** (from ~$13.78): Brent down $5.64, WTI down $2.46 against the prior
  price week ([[energy-prices]]).
- The road-fuel panel **advanced to a `fetchedAt` 2026-12-15T06:04Z fetch** (prior 2026-12-08), first seen on the
  12-16 pull (the 12-15 pull still carried the 12-08 fetch) and unchanged on 12-17. Of rows with a comparison,
  **37 of 46** diesel rows fell, 6 rose and 3 were flat (was 42 of 46 down); **32 of 46** petrol rows fell, 11 rose
  and 3 were flat (was 36 of 45 down). German diesel **€2.101/L** (−1.00% w/w) and E5 **€1.933/L** (−0.51%);
  Finland's diesel **€2.4719/L** (+4.29%); Denmark's E5 **€2.0566/L** (−12.24%). Largest diesel fall New Zealand
  −7.04%, largest diesel rise Sweden +13.52%; largest petrol fall Canada −14.87% (a monthly mean dated 2026-11-01),
  largest petrol rise Austria +6.82% ([[fuel-prices]]).
- The panel grew to **50 countries** (was 48) on **12 of 13** sources, with `allSourcesFresh: false`; `failedSources`
  stays **Spain-Minetur**. The new rows are Zimbabwe (diesel ≈ $2.01/L, petrol ≈ $1.98/L, observed 2026-12-11) and
  Thailand (diesel ≈ $1.14/L, petrol ≈ $1.13/L, observed 2026-12-14), neither with a w/w figure. **Norway**
  (≈ $2.71/L diesel, $2.55/L petrol, a monthly mean dated 2026-10-01) is priciest on both; **Qatar**
  (≈ $0.56/L diesel, ≈ $0.58/L petrol, unchanged row dated 2026-11-01) is cheapest on both. Observation dates run
  2026-07-08 → 2026-12-15, so the cross-country ranking mixes print vintages ([[fuel-prices]]).

## Reading the week

- The 2026-12-15 pull was flat for crude stocks and spot prices (still on 2026-12-04, identical to 12-13); the
  road-fuel panel refreshed on the 12-16 pull, and the crude-stock and spot-crude feeds advanced to the 2026-12-11
  week on the 12-17 pull. Crude stocks drew for the first time in six weeks (422.481 Mb, −2.07 Mb), both spot
  benchmarks fell — Brent $93.49 (−5.7%), WTI $82.89 (−2.9%) — narrowing the spread to about $10.60, and gas
  storage stayed at 3,811 Bcf (−23 Bcf). On the 12-15 fetch more pump-price rows fell than rose, by a smaller margin
  than on the 12-08 fetch. No later weekly figure is published upstream yet. azimuth reports the recorded levels and
  moves and takes no view on where storage or prices go next ([[natural-gas-storage-eu]],
  [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- Data note: all four sources have an L1 note on each of 2026-12-15, 12-16 and 12-17 (and 12-13); there is no
  2026-12-14 pull. The gas-storage notes match 12-13 in every field other than the retrieval timestamp
  ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).

## Changelog
- 2026-12-17 — daily-ingest synthesis (2026-W51): absorbed the 2026-12-15 → 2026-12-17 pulls, read against 2026-12-13 (no 2026-12-14 pull). New weekly prints for the week ending 2026-12-11, first seen 12-17: US crude 422.481 Mb (−2.074 Mb, first draw after five builds) and spot Brent $93.49 (−5.7% w/w) / WTI $82.89 (−2.9% w/w), spread ~$10.60 (was ~$13.78). EU gas storage unchanged at 3,811 Bcf (week ending 12-04, −23 Bcf). Road-fuel panel refreshed to a 2026-12-15 fetch on the 12-16 pull (50 countries, was 48; 12 of 13 sources; German diesel €2.101/L, E5 €1.933/L; 37 of 46 diesel rows down) ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-12-14 — daily-ingest synthesis (2026-W50): absorbed the 2026-12-11 → 2026-12-13 pulls, a flat cycle. All four channels re-pulled on each day with values identical to 12-10: EU gas storage 3,811 Bcf (week ending 12-04, −23 Bcf, third straight draw), US crude 424.555 Mb (+2.36 Mb, fifth straight build), Brent $99.13 (+3.9% w/w) / WTI $85.35 (+3.1% w/w), spread ~$13.78, road-fuel panel still on its 2026-12-08 fetch (48 countries, German diesel €2.105/L, E5 €1.927/L). No new weekly period landed; rewrote the intro, at-a-glance, storage, price and reading sections as holds ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-12-10 — daily-ingest synthesis (2026-W50): absorbed the 2026-12-07 → 2026-12-10 pulls. New weekly prints for the week ending 2026-12-04: US crude 424.555 Mb (+2.36 Mb, fifth straight build) and spot Brent $99.13 (+3.9% w/w) / WTI $85.35 (+3.1% w/w), spread ~$13.78 (was ~$12.65), both first seen 12-09; EU gas storage 3,811 Bcf (−23 Bcf, third straight draw), first seen 12-10. Road-fuel panel refreshed to a 2026-12-08 fetch (48 countries, 12 of 13 sources, failing source Spain-Minetur): German diesel €2.105/L (−1.52% w/w), E5 €1.927/L (−2.45%), 42 of 46 diesel rows down ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-12-06 — daily-ingest synthesis (2026-W49): absorbed the 2026-12-04 → 2026-12-06 pulls. New weekly prints for the week ending 2026-11-27, first seen 12-04 and held through 12-06: EU gas storage 3,834 Bcf (−24 Bcf, second straight draw), US crude 422.19 Mb (+3.29 Mb, fourth straight build), Brent $95.43 (+2.3% w/w) / WTI $82.78 (−5.9% w/w), spread ~$12.65 (was ~$5.34). Road-fuel panel unchanged on its 2026-12-01 fetch (48 countries, 12 of 13 sources) ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-12-03 — daily-ingest synthesis (2026-W49): absorbed the 2026-12-02 and 2026-12-03 pulls (no 2026-12-01 L1 folder; ingest skipped that day). EU gas storage 3,858 Bcf (week ending 11-20, −24 Bcf), US crude 418.91 Mb (+1.11 Mb) and Brent $93.33 / WTI $87.99 (spread ~$5.34) all held value-identical to 11-30. The road-fuel panel refreshed to a 2026-12-01 fetch: 48 countries (was 43) on 12 of 13 sources (Brazil failing), German diesel €2.125/L (was €2.215), E5 €1.964/L (was €2.030), Norway priciest and Qatar cheapest on both fuels ([[fuel-prices]], [[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]]).
- 2026-12-02 — daily-ingest synthesis (2026-W49): absorbed the 2026-11-30 pull, still flat. All four channels re-pulled with values identical to 11-26: EU gas storage 3,858 Bcf (week ending 11-20, −24 Bcf), US crude 418.91 Mb (+1.11 Mb), Brent $93.33 / WTI $87.99 (spread ~$5.34), road-fuel panel still on its 2026-11-24 fetch. No new weekly period landed; widened the flat-cycle window to 11-27 → 11-30 ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-30 — daily-ingest synthesis (2026-W48): absorbed the 2026-11-27 → 2026-11-29 pulls, a flat cycle. All four channels re-pulled on each day with values identical to 11-26: EU gas storage 3,858 Bcf (week ending 11-20, −24 Bcf first draw), US crude 418.91 Mb (+1.11 Mb, third build), Brent $93.33 / WTI $87.99 (spread ~$5.34), road-fuel panel still on its 2026-11-24 fetch (43 countries, German diesel €2.215/L, E5 €2.030/L). No new weekly period landed; rewrote the intro, at-a-glance, storage, price and reading sections as holds ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-27 — daily-ingest synthesis (2026-W48): absorbed the 2026-11-23 → 2026-11-26 pulls. EU gas storage drew −24 Bcf to 3,858 Bcf (week ending 11-20) — first draw after 31 straight builds; US crude built a third week (+1.11 Mb to 418.91 Mb), so the stockpiles diverged for the first common week. Spot crude advanced to the 11-20 week and split: Brent $93.33 (+0.6%), WTI $87.99 (−3.1%), spread ~$5.34 (from ~$2.00). Road-fuel panel refreshed to its 2026-11-24 fetch: 43 countries (Zimbabwe dropped), 37 of 43 diesel rows down, German diesel €2.215/L, E5 €2.030/L; Finland now priciest diesel, Malaysia cheapest petrol ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-23 — daily-ingest synthesis (2026-W47): absorbed the 2026-11-20 → 2026-11-22 pulls, a gas-only cycle. EU gas storage built a thirty-first straight week to 3,882 Bcf (week ending 2026-11-13, +20 Bcf, the smallest add in the eight-week series; +467 Bcf across 09-25 → 11-13), landing on the 11-20 pull. US crude inventories (417.80 Mb, +3.38 Mb, same week), spot crude (Brent $92.78, WTI $90.78, spread ~$2.00) and the road-fuel panel's 2026-11-17 fetch (DE diesel €2.253/L, E5 €2.067/L) held. Both stockpiles now report 11-13 and both built. Rewrote the intro, at-a-glance, storage and reading sections ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-20 — daily-ingest synthesis (2026-W47): absorbed the 2026-11-16 → 2026-11-19 pulls, a crude-and-pump cycle. US crude inventories built a second straight week to 417.80 Mb (week ending 2026-11-13, +3.38 Mb). Spot crude advanced to the 11-13 week on the 11-19 pull and fell again: Brent $92.78 (−7.6%), WTI $90.78 (−5.4%), spread ~$2.00 (from ~$4.44). The road-fuel panel landed its 2026-11-17 fetch and eased broadly (38 of 44 diesel rows down; DE diesel €2.253/L, E5 €2.067/L); it shrank to 44 countries on 10 of 11 sources (New Zealand failed, Qatar gone), Norway now priciest and Taiwan cheapest on both grades. EU gas storage carried 3,862 Bcf (week ending 2026-11-06). Rewrote the intro, at-a-glance, storage, price and reading sections ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]], [[natural-gas-storage-eu]]).
- 2026-11-16 — daily-ingest synthesis (2026-W46): absorbed the 2026-11-13 → 2026-11-15 pulls, an upstream cycle. EU gas storage built a thirtieth straight week to 3,862 Bcf (week ending 2026-11-06, +61 Bcf; +511 Bcf across the eight-week series). US crude inventories built +4.66 Mb to 414.42 Mb for the same week, the first build after five draws. Spot crude advanced to the 2026-11-06 week and fell: Brent $100.41 (−17.1%), WTI $95.97 (−9.1%); the WTI row returned from 11-13 and the spread narrowed to ~$4.44 (from ~$15.58). The 46-country road-fuel panel carried its 2026-11-10 fetch (DE diesel €2.282/L, E5 €2.128/L; Norway / Denmark priciest, Qatar cheapest). Rewrote the intro, at-a-glance, storage, price and reading sections ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-13 — daily-ingest synthesis (2026-W46): absorbed the 2026-11-09 → 2026-11-12 pulls, a fuel-panel cycle. EU gas storage (3,801 Bcf, week ending 2026-10-30) and US crude inventories (409.76 Mb, same week) carried unchanged. Spot crude carried its 2026-10-30 week (Brent $121.17); the price feed gained `priceSource`/`priceBasis`/`frequency`/`stale` fields from 11-10 and the 11-12 pull dropped the WTI row (last $105.59 on 11-11), so no 11-12 spread. Road-fuel panel landed its 2026-11-10 fetch: 46 countries on 11 of 11 sources (Iceland, Taiwan, Norway in; Ghana out), DE diesel €2.282/L, E5 €2.128/L; priciest diesel now Norway (September monthly mean), priciest petrol Denmark, Qatar cheapest ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-08 — daily-ingest synthesis (2026-W45): absorbed the 2026-11-06 → 2026-11-08 pulls, a gas-only cycle. EU gas storage built a twenty-ninth straight week to 3,801 Bcf for the week ending 2026-10-30 (+77 Bcf from 3,724; +503 Bcf across the eight-week series). US crude inventories held at 409.76 Mb (week ending 2026-10-30, fifth straight draw, carried), so both stockpiles now report the same week on opposite tracks. Spot crude carried its 2026-10-30 week (WTI $105.59, Brent $121.17, spread ~$15.58); the 44-country road-fuel panel carried its 2026-11-03 fetch unchanged (DE diesel €2.298/L, E5 €2.167/L; Finland/Denmark priciest, Qatar cheapest) ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-11-05 — daily-ingest synthesis (2026-W45): absorbed the 2026-11-02 → 2026-11-05 pulls. EU gas storage held at 3,724 Bcf (week ending 2026-10-23, carried). US crude drew a fifth straight week to 409.76 Mb (week ending 2026-10-30, −0.87 Mb). Spot crude advanced a fresh week: WTI $105.59 (−1.5%), Brent $121.17 (+0.1%), spread ~$15.58 (from ~$13.85). Road-fuel panel refreshed (fetched 2026-11-03, mostly 2026-10-26 observations) and broadened 32 → 44 countries with all 8 sources fresh (New Zealand restored + 11 new); DE diesel €2.298/L, E5 €2.167/L; Finland / Denmark priciest; Qatar cheapest on both (2026-10-01 print, vintage mix noted). Rewrote all sections. Observed-only framing held ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).

- 2026-11-01 — daily-ingest synthesis (2026-W44): absorbed the 2026-10-28 → 2026-11-01 pulls — a three-feed upstream movement cycle, the pump the lone hold. EU gas storage advanced a fresh reporting week to 3,724 Bcf for the week ending 2026-10-23 (+80 Bcf w/w from 3,644, the twenty-eighth straight build and a re-acceleration from +77). US crude inventories drew a fourth straight week to 410.63 million barrels for the same week (−1.89 Mb w/w from 412.52, the draw decelerating off the −3.06 / −8.56 / −3.19 Mb run). Spot crude advanced a fresh price week and split hard — WTI $107.17/barrel (+7.2% w/w from $99.93) surged while Brent $121.02/barrel (−3.6% w/w from $125.59) eased, collapsing the Brent–WTI spread to ~$13.85 from ~$25.7, the tightest gap of the brief's run. The road-fuel panel held its 2026-10-19 observations (German diesel €2.266/L, E5 €2.179/L, Finland priciest diesel, Denmark priciest petrol, Malaysia cheapest, New Zealand failing the pull, 32 countries, `allSourcesFresh: false`). Rewrote the intro, at-a-glance, storage, price and reading sections around the whole-upstream-chain advance (gas building, crude drawing, WTI surging toward Brent) against the held pump ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-27 — daily-ingest synthesis (2026-W44): absorbed the 2026-10-27 pull — a single-feed pump-side movement cycle, the mirror of the prior gas-side one, the gas, crude and spot sides all held. The road-fuel panel advanced a fresh observation week to 2026-10-19 and eased at the margin: German diesel €2.266/L (−0.25% w/w from €2.270), E5 €2.179/L (−1.65% w/w from €2.214), steepest easing on petrol (Luxembourg −4.76%, Sweden −3.17%, Netherlands −2.96%, Denmark −2.08%) against Estonia diesel +2.36%, Luxembourg diesel +1.69% and Slovakia +1.64%/+2.04% up; Finland priciest diesel (€2.5318/L), Denmark priciest petrol (€2.6048/L E5), Malaysia cheapest, New Zealand failing the pull (32 countries, `allSourcesFresh: false`). EU gas storage held at 3,644 Bcf for the week ending 2026-10-16 (+77 Bcf, the twenty-seventh straight build), US crude inventories held at 412.52 Mb for the same week (−3.06 Mb, the third straight draw), and spot crude held at WTI $99.93/barrel (+3.1% w/w) / Brent $125.59/barrel (−1.4% w/w), the Brent–WTI spread still ~$25.7. Rewrote the intro, at-a-glance, storage, price and reading sections around the pump easing onto a fresh observation week against the held upstream ([[fuel-prices]], [[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]]).
- 2026-10-26 — daily-ingest synthesis (2026-W44): absorbed the 2026-10-23 → 2026-10-26 pulls — a single-feed gas-side movement cycle, the oil side and the pump both held. EU gas storage advanced a fresh reporting week to 3,644 Bcf for the week ending 2026-10-16 (+77 Bcf w/w, up from 3,567 Bcf for 10-09) — the twenty-seventh straight build and a re-acceleration from the prior +67 Bcf add, the firmest weekly add since the record +85 Bcf for 10-02. US crude inventories held at 412.52 million barrels for the week ending 2026-10-16 (−3.06 Mb, the third straight draw) with no fresh reporting week. Spot crude held at WTI $99.93/barrel (+3.1% w/w) and Brent $125.59/barrel (−1.4% w/w), the Brent–WTI spread still ~$25.7, no fresh price week. The road-fuel panel held at its 2026-10-12 observations (pulled 2026-10-20) — German diesel €2.270/L, E5 €2.214/L, priciest diesel Finland, priciest petrol Denmark, Malaysia cheapest, New Zealand failing the pull (32 countries). Rewrote the intro, at-a-glance, storage, price and reading sections around the re-accelerating gas build against the held crude stock, held screen and held pump ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-22 — daily-ingest synthesis (2026-W43): a three-feed movement cycle, gas the lone hold. US crude inventories advanced a fresh reporting week to 412.52 million barrels for the week ending 2026-10-16 (−3.06 Mb w/w, the third straight draw off the 424.13 Mb/09-25 base, following −8.56 Mb for 10-09 and −3.19 Mb for 10-02). Spot crude split direction for the first time in this brief's run — WTI $99.93/barrel (+3.1% w/w, from $96.88) and Brent $125.59/barrel (−1.4% w/w, from $127.43), the Brent–WTI spread narrowing to ~$25.7 from ~$30.6. The road-fuel panel advanced a fresh observation week to 2026-10-12 and rebounded modestly after the prior cycle's sharp −6/−7% plunge: German diesel €2.270/L (+0.93% w/w, from €2.254), E5 €2.214/L (+1.04% w/w, from €2.196), 24 of 32 markets down on diesel against 8 up (steepest falls Estonia −3.76% / Sweden −3.01% / Slovenia −2.98%, steepest rises Poland +1.93% / Austria +1.34% / Hungary +0.94%), priciest diesel still Finland, priciest petrol still Denmark, Malaysia cheapest, New Zealand still failing the pull. EU gas storage carried no fresh reporting week — held at 3,567 Bcf for the week ending 2026-10-09 (+67 Bcf, the twenty-sixth straight build, decelerating from the record +85 Bcf); this also corrects the brief's running figure, which had lagged at the 2026-10-02 print (3,500 Bcf) even though the 10-09 print was already live in the feed by the 2026-10-16 pull. Rewrote the intro, at-a-glance, storage, price and reading sections around the crude-draw / Brent-pullback / pump-rebound move against the held gas build ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]], [[natural-gas-storage-eu]]).
- 2026-10-16 — daily-ingest flowback (2026-W42): an honest flat cycle. The 2026-10-14 and 2026-10-15 WorldMonitor pulls carried no new reporting period in any of the four feeds — EU gas storage (3,500 Bcf, week ending 2026-10-02, +85 Bcf, twenty-fifth build), US crude inventories (424.13 Mb, 2026-10-02, −3.19 Mb), spot crude (WTI $98.07 +4.8% w/w, Brent $120.03 +2.5% w/w, Brent over $120, spread ~$22) and the road-fuel panel (2026-10-05 observations, German diesel €2.254/L −7.61%, E5 €2.196/L −6.46%, 26 of 32 markets down on diesel, Finland priciest diesel, Denmark priciest petrol, Malaysia cheapest, New Zealand failing the pull, 32 countries) were byte-identical to the 2026-10-13 ingest apart from the retrieval timestamp. Figures held with no fabricated movement; `updated` advanced so the freshness gate records the latest L1 day was absorbed ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-13 — daily-ingest synthesis (2026-W42): absorbed the 2026-10-12 → 2026-10-13 pulls — a single-feed pump-side movement cycle, the mirror of the prior gas-side one. The road-fuel panel advanced a fresh observation week to 2026-10-05 and turned sharply lower: German diesel €2.254/L (−7.61% w/w, from €2.437), E5 €2.196/L (−6.46%, from €2.345), 26 of 32 markets down on diesel against 6 up (steepest falls Poland −14.45% / Germany −7.61% / Estonia −6.49%, steepest rises Brazil +4.21% / Ireland +1.81% / UK +1.21%); priciest diesel Finland, priciest petrol Denmark, Malaysia cheapest on both, New Zealand still failing the pull (32 countries). EU gas storage (3,500 Bcf, week ending 2026-10-02, +85 Bcf, twenty-fifth build), US crude inventories (424.13 Mb, 2026-10-02, −3.19 Mb) and spot crude (WTI $98.07 +4.8% w/w, Brent $120.03 +2.5% w/w, Brent over $120, spread ~$22) all carried no fresh reporting week and were held. Rewrote the intro, at-a-glance, storage, price and reading sections around the broad pump easing catching down to the held upstream ([[fuel-prices]], [[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]]).
- 2026-10-11 — daily-ingest synthesis (2026-W41): absorbed the 2026-10-09 → 2026-10-11 pulls — a single-feed gas-side movement cycle. EU gas storage advanced a fresh reporting week to 3,500 Bcf for the week ending 2026-10-02 (+85 Bcf w/w, up from 3,415 Bcf for 09-25) — the twenty-fifth straight build and the largest weekly add of the whole refill run, still accelerating from +64 Bcf. US crude inventories (424.13 Mb, week ending 2026-10-02, −3.19 Mb), spot crude (WTI $98.07 +4.8% w/w, Brent $120.03 +2.5% w/w, Brent over $120, spread ~$22) and the road-fuel panel (2026-09-28 observations, German diesel €2.437/L, E5 €2.345/L, Denmark priciest on both, Malaysia cheapest, New Zealand failing the pull, 32 countries) all carried no fresh reporting week and were held. Rewrote the intro, at-a-glance, storage, price and reading sections around the record-of-run gas build against the held oil stock, held screen and held pump ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-08 — daily-ingest synthesis (2026-W41): absorbed the 2026-10-07 and 2026-10-08 pulls — a flat 10-07 then a two-feed oil-side movement cycle on 10-08. The US crude-inventory feed advanced a fresh reporting week to 424.13 Mb for the week ending 2026-10-02 (−3.19 Mb w/w, the first draw after the +0.9 Mb build to 427.32 Mb for 09-25). Spot crude rose a fresh price week to WTI $98.07 (+4.8% w/w, from $93.57) and Brent $120.03 (+2.5% w/w, from $117.08), Brent back over $120, spread ~$22. EU gas storage (3,415 Bcf, week ending 2026-09-25, +64 Bcf, twenty-fourth build) and the road-fuel panel (2026-09-28 observations, German diesel €2.437/L, E5 €2.345/L, Denmark priciest on both, New Zealand failing the pull, 32 countries) carried no fresh reporting week and were held. Rewrote the intro, at-a-glance, storage, price and reading sections around the re-coupled tight-stocks/rising-price oil move against the held gas build and held pump ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-10-06 — daily-ingest synthesis (2026-W41): absorbed the 2026-10-05 and 2026-10-06 pulls — a single-feed pump-side movement cycle. The road-fuel panel advanced a fresh observation week to 2026-09-28 and turned broadly lower: German diesel €2.437/L (−2.26% w/w, from €2.457), E5 €2.345/L (−1.58%, from €2.348), 22 of 32 markets down on diesel against 10 up (steepest falls Netherlands −3.48% / Latvia −3.1% / Finland −2.71%, steepest rises Estonia +4.42% / Cyprus +2.33%); the most-expensive diesel shifted Netherlands → Denmark (€2.5417/L), Denmark also priciest petrol (€2.6581/L), Malaysia cheapest, New Zealand still failing the pull (32 countries). EU gas storage (3,415 Bcf, week ending 2026-09-25, +64 Bcf, twenty-fourth build), US crude inventories (427.32 Mb, 09-25, EIA commercial-crude series) and spot crude (WTI $93.57 −9.6% w/w, Brent $117.08 −5.7% w/w) all carried no fresh reporting week and were held. Rewrote the intro, at-a-glance, price and reading sections around the pump-only decline against the held upstream ([[fuel-prices]], [[energy-prices]], [[crude-oil-inventories]], [[natural-gas-storage-eu]]).
- 2026-10-04 — daily-ingest synthesis (2026-W40): absorbed the 2026-10-04 pull, a clean hold across all four feeds — none prints daily and no fresh weekly report was due. EU gas storage held at 3,415 Bcf (week ending 2026-09-25, +64 Bcf, the twenty-fourth straight build), US crude inventories held at 427.32 Mb (09-25, EIA commercial-crude series), spot crude held (WTI $93.57 −9.6% w/w, Brent $117.08 −5.7% w/w) and the road-fuel panel held at its 2026-09-21 observations (German diesel €2.457/L, E5 €2.348/L, 32 countries). Bumped the cutoff to the 10-04 pull and softened the intro / at-a-glance / reading framing from "this cycle's move" to "latest print re-confirmed"; no figure changed. Observed-only framing held ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-03 — daily-ingest synthesis (2026-W40): absorbed the 2026-10-02 and 2026-10-03 pulls — a gas-side build cycle with a crude-feed re-base, the price screen and the pump both held. EU gas storage advanced a fresh reporting week to 3,415 Bcf (week ending 2026-09-25, +64 Bcf), the twenty-fourth straight build and the largest weekly add of the whole refill run. The US crude-inventory feed re-based to the EIA commercial-crude series, now reporting 427.32 Mb for 2026-09-25 (+0.9 Mb w/w, off 426.4 Mb for 09-18); the prior ~711 Mb figure was a feed-scale artifact and is not comparable, so no cross-break week-on-week stock delta is drawn. Spot crude held (WTI $93.57 −9.6%, Brent $117.08 −5.7%, no fresh price week) and the road-fuel panel held at its 2026-09-21 observations (German diesel €2.457/L, E5 €2.348/L, New Zealand still failing the pull). Rewrote the intro, at-a-glance, storage, price and reading sections around the record-of-run gas build and the honest crude re-base ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-10-01 — daily-ingest synthesis (2026-W40): absorbed the 2026-10-01 pull — a two-feed oil-side
  movement cycle that decoupled the screen from the stockpile. Spot crude sold off a fresh price week
  to WTI $93.57 (−9.6% w/w, from $103.54) and Brent $117.08 (−5.7% w/w, from $124.15), Brent back under
  $120 and the Brent–WTI spread widening to ~$23.5. US crude inventories advanced a fresh reporting week
  to 711.09 Mb for the week ending 2026-09-25 (+0.14 Mb / +137 thousand barrels, a second straight small
  build off the 09-18 base) — the stockpile now near-flat. EU gas storage (3,351 Bcf, week ending
  2026-09-18, +53 Bcf, twenty-third build) and the road-fuel panel (2026-09-21 observations, German
  diesel €2.457/L, E5 €2.348/L, New Zealand still failing the pull) both carried no fresh period and were
  held. Rewrote the intro, at-a-glance, storage, price and reading sections around the price-side reversal
  against a near-flat crude stock ([[energy-prices]], [[crude-oil-inventories]], [[natural-gas-storage-eu]],
  [[fuel-prices]]).
- 2026-09-30 — daily-ingest synthesis (2026-W40): absorbed the 2026-09-29 pull — a single-feed
  pump-side movement cycle (mirror of the prior gas-side one). Only the road-fuel panel advanced,
  to its 2026-09-21 observations: German diesel €2.457/L (+0.49% w/w, from €2.426), E5 petrol
  €2.348/L (−1.16% w/w, from €2.357) — the two fuels split; steepest diesel rises Slovenia +5.71% /
  Sweden +4.69% / Greece +3.98% / Romania +3.82% / Spain +3.76%, only Luxembourg −1.20% and Malta
  −0.79% down; most-expensive diesel shifted Finland → Netherlands (€2.579/L), Denmark stayed
  priciest petrol (€2.618/L), Malaysia cheapest; New Zealand failed the pull (32 countries fresh).
  EU gas storage (3,351 Bcf, week ending 2026-09-18, +53 Bcf, twenty-third build), US crude
  inventories (710.95 Mb, week ending 2026-09-18) and spot crude (WTI $103.54 / Brent $124.15, WTI
  back in the payload after the 09-27 drop) all carried no fresh reporting week and were held.
  Rewrote the intro, at-a-glance, storage, price and reading sections around the pump-only advance
  ([[fuel-prices]], [[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]]).
- 2026-09-28 — daily-ingest synthesis (2026-W39): absorbed the 2026-09-27 pull — a single-feed
  gas-side movement cycle. EU gas storage advanced a fresh reporting week to 3,351 Bcf for the
  week ending 2026-09-18 (+53 Bcf w/w, the twenty-third straight build, the largest weekly add of
  the run, up from +44 Bcf). US crude inventories (710.95 million barrels, week ending
  2026-09-18, +2.6 Mb), spot crude (WTI $103.54 +4.5% / Brent $124.15 +11%) and the road-fuel
  panel (2026-09-14 observations: German diesel €2.426/L, E5 €2.357/L) all carried no fresh
  reporting week and were held from the 2026-09-24 synthesis. Rewrote the intro, at-a-glance,
  storage, price and reading sections around the gas-only advance — the refill side accelerating
  alone while the rest of the chain sits idle ([[natural-gas-storage-eu]]).
- 2026-09-24 — daily-ingest synthesis (2026-W39): absorbed the 2026-09-24 pull — a two-feed
  oil-side movement cycle that split the chain. US crude inventories turned to a build — +2.6 Mb
  to 710.95 Mb for the week ending 2026-09-18, the first build after five straight draws. Spot
  crude rallied a second large leg — WTI $103.54 (+4.5%) / Brent $124.15 (+11%), up from
  $99.08 / $111.83, Brent over $120 for the first time and the Brent–WTI spread widening to ~$20.6.
  EU gas storage (3,298 Bcf, week ending 2026-09-11) and the road-fuel panel (2026-09-14
  observations) both carried no fresh reporting week and were held. Rewrote the intro, at-a-glance,
  storage, price and reading sections around the breaking of the tight-stock/rising-price coupling
  (crude stock loosening while the screen climbs) and the pump now lagging the rising screen
  ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-09-23 — daily-ingest synthesis (2026-W39): absorbed the 2026-09-22 pull after a 20-day
  curator gap — a full four-feed advance cycle, every feed moved. Spot crude rallied its largest
  single leg since the brief began — WTI $99.08 (+8.7%) / Brent $111.83 (+12.9%), up from
  $87.35 / $94.20, spread widening to ~$12.8. US crude inventories drew four further weeks to
  708.4 Mb for the week ending 2026-09-11 (−7.6 / −1.6 / −1.0 Mb, the third through fifth straight
  draws off the 08-21 base). EU gas storage advanced three reporting weeks to 3,298 Bcf (+30 to
  3,214 for 08-28, +40 to 3,254 for 09-04, +44 to 3,298 for 09-11 — the twentieth through
  twenty-second straight builds, re-accelerating). The road-fuel panel advanced to 2026-09-14
  observations, firming broadly — German diesel €2.426/L (+3.33% w/w), E5 €2.357/L (+0.26% w/w),
  Estonia diesel +6.53% / Germany +3.33% / Sweden +3.16% up against Slovenia −2.22% and Sweden E5
  −5.47%; Malaysia cheapest, Denmark priciest petrol, Finland priciest diesel. Rewrote the intro,
  at-a-glance, storage, price and reading sections around the widening stockpile split (gas
  re-accelerating, crude fifth-straight-drawing) and the whole-chain move up
  ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-09-02 — daily-ingest synthesis (2026-W36): absorbed the 2026-09-01 pull — a single-feed
  advance cycle. Only the road-fuel panel moved, to fresh 2026-08-24 observations, and the prior
  cycle's +6.42% German-diesel jump did not extend: German diesel €2.286/L (+0.12% w/w), E5
  €2.245/L (−0.5% w/w), largest movers Croatia diesel +4.49% / US +3.63% / Belgium +3.05% up
  against Romania −5.16% / Slovenia −2.47% down; Malaysia cheapest, Denmark priciest petrol,
  Netherlands priciest diesel. The three upstream feeds held their 2026-08-21 reporting weeks —
  EU gas storage 3,184 Bcf (+15, nineteenth build), US crude inventories 718.6 Mb (−3.6 Mb,
  second draw), spot crude WTI $87.35 / Brent $94.20. Updated the intro, at-a-glance, price and
  reading sections around the flattening pump against an unchanged screen; the re-diverging
  stockpile split carried intact ([[fuel-prices]], [[energy-prices]], [[crude-oil-inventories]],
  [[natural-gas-storage-eu]]).
- 2026-08-31 — daily-ingest synthesis (2026-W36): absorbed the 2026-08-21 through 08-31 pulls —
  a four-feed advance cycle, no feed held. EU gas storage advanced two reporting weeks to
  3,184 Bcf (+16 Bcf to 3,169 for the week ending 2026-08-14, then +15 Bcf to 3,184 for the week
  ending 2026-08-21 — the eighteenth and nineteenth straight builds, both decelerating from
  +36 Bcf). US crude inventories advanced a fresh reporting week to 718.6 Mb for the week ending
  2026-08-21 (−3.6 Mb, a second straight draw after the −0.9 Mb draw that ended the one-week
  +11.3 Mb build). Spot crude climbed further to WTI $87.35 (+3.9%) / Brent $94.20 (+1.8%), up
  from $84.05 / $92.51, narrowing the Brent–WTI spread to ~$6.9 from ~$8.5. The road-fuel panel
  advanced to 2026-08-17 observations — German diesel €2.266/L (+6.42% w/w), E5 €2.239/L
  (+5.45% w/w), most-expensive diesel shifting back Finland → Netherlands, Malaysia still
  cheapest, Denmark still priciest petrol. Rewrote the intro, at-a-glance, storage, price and
  reading sections around the re-diverging stockpiles (gas building nineteen straight / crude
  drawing again) and the pump panel closing its lag with the rallying screen
  ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-08-20 — daily-ingest synthesis (2026-W34): absorbed the 2026-08-18 through 08-20 pulls — a three-feed movement cycle. Spot crude rallied to WTI $84.05 (+6.5%) / Brent $92.51 (+5.3%) from the held $78.94 / $87.86, recovering much of the 08-13 leg down (spread ~$8.5). US crude inventories advanced a fresh reporting week to 722.2 Mb for the week ending 2026-08-14 (−0.9 Mb, the first draw after the +11.3 Mb build to 723.1 Mb). The road-fuel panel advanced to 2026-08-10 observations — German diesel €2.149/L (−2.43% w/w), E5 €2.143/L (−1.63%), most-expensive diesel shifting Netherlands → Finland, Malaysia still cheapest. EU gas storage held at 3,153 Bcf (week ending 2026-08-07, seventeenth build, no fresh week). Rewrote the intro, at-a-glance, storage, price and reading sections around the re-diverging stockpiles (gas building / crude drawing) and the pump downshift into a rallying screen ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-08-17 — daily-ingest synthesis (2026-W34): an honest flat cycle — the 08-17 WorldMonitor pull repeated the 08-16 pull byte-for-byte across all four feeds. EU gas storage holds at 3,153 Bcf (week ending 2026-08-07, seventeenth straight build); US crude inventories hold at 723.1 million barrels (+11.3 Mb build, week ending 2026-08-07); spot crude holds at WTI $78.94 / Brent $87.86; the road-fuel panel still carries its 2026-08-03 observations (German diesel €2.208/L, E5 €2.184/L). No feed advanced a new reporting period; figures held with no fabricated movement. Rewrote the intro, at-a-glance, storage, price and reading sections around the held-flat picture; `week` and `updated` advanced so the freshness gate records the latest L1 day was absorbed. ([[natural-gas-storage-eu]], [[crude-oil-inventories]]).
- 2026-08-16 — daily-ingest synthesis (2026-W33): absorbed the 2026-08-07 through 2026-08-16 pulls — a full four-feed reversal cycle. Spot crude fell two legs from the carried WTI $88.58 / Brent $96.12 — to $84.51 / $91.63 (08-08) then $78.94 / $87.86 (08-13), holding into 08-16 (WTI ~−11%, Brent ~−9%, spread ~$8.9). US crude inventories ended their draw run: a sixteenth near-flat draw to 711.8 Mb (07-31, −0.4 Mb), then a +11.3 Mb build to 723.1 Mb (08-07) — the first build after sixteen straight draws. EU gas storage advanced two reporting weeks to 3,153 Bcf (+33 Bcf to 3,117 for 07-31, +36 Bcf for 08-07 — sixteenth and seventeenth builds, re-accelerating from +28). The road-fuel panel advanced to 08-03 observations — German diesel €2.208/L (+1.05% w/w), E5 €2.184/L (−0.28%). Rewrote the intro, at-a-glance, storage, price and reading sections around the oil-tightening reversal and the converging (both-building) stockpile split ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-06-15 — first synthesis cycle: storage/inventory/price sections written from the
  2026-06-15 L1 day (engine-landing seed).
- 2026-06-16 — first REAL ingest cycle: rewrote every section from the live 2026-06-16
  WorldMonitor day. Replaced the seed's placeholder figures (TTF/baseload values absent from
  the live feed) with the actual data — EU gas storage 2,686 Bcf (+108 Bcf w/w), US crude
  775.7 Mb (−15.2 Mb w/w, 8th straight draw), WTI $96.87 / Brent $98.95, German diesel
  €1.87/L. Added a "Reading the week" synthesis of the gas-vs-oil divergence.
- 2026-06-18 — multi-theme cycle: refreshed from the live 2026-06-18 ingest. Crude drew a
  ninth straight week to 758.5 Mb (−17.2 Mb w/w) but WTI/Brent fell ~5% to $92.16/$93.76 —
  reframed "Reading the week" around the stocks-tightening-yet-price-softening divergence
  (demand-side read). Part of the cycle that added the Geophysical brief alongside this one.
- 2026-06-20 — daily-ingest refresh: EU gas storage advanced one reporting week to 2,759 Bcf
  for the week ending 2026-06-12 (+73 Bcf w/w, ninth straight gain but the smallest build in
  four weeks, down from +108 Bcf). Crude inventories, WTI/Brent and pump prices were unchanged
  from the prior reporting week. Added the decelerating-refill read to the storage and
  reading-the-week sections.
- 2026-06-23 — daily-ingest flowback (2026-W26): the live 2026-06-23 WorldMonitor pull carried
  no new reporting week — gas storage (2,759 Bcf, week ending 2026-06-12), crude inventories
  (758.5 Mb), WTI/Brent ($92.16/$93.76) and the EU/German pump panel were byte-identical to the
  2026-06-20 ingest (only the retrieval timestamp moved). Honest flat-week cycle: figures held,
  no fabricated movement; the brief's `updated` was advanced so the freshness gate records that
  the latest L1 day was absorbed ([[natural-gas-storage-eu]], [[crude-oil-inventories]],
  [[energy-prices]], [[fuel-prices]]).
- 2026-06-25 — daily-ingest flowback (2026-W26): a movement cycle. The crude-inventory feed
  advanced a fresh reporting week — 743.3 Mb for the week ending 2026-06-19 (−15.1 Mb w/w, the
  tenth straight draw) — and the spot crude benchmarks dropped sharply to WTI $81.36 (−11.7%)
  and Brent $81.00 (−13.6%), down ~$11 each from the prior cycle. EU gas storage (2,759 Bcf)
  and the road-fuel panel carried no new reporting week and were held. Rewrote the at-a-glance,
  inventory, price and reading sections around the widening tight-stocks / falling-price
  divergence ([[crude-oil-inventories]], [[energy-prices]], [[natural-gas-storage-eu]],
  [[fuel-prices]]).
- 2026-06-26 — daily-ingest flowback (2026-W26): a gas-side movement cycle. EU gas storage
  advanced a fresh reporting week to 2,835 Bcf for the week ending 2026-06-19 (+76 Bcf w/w, the
  tenth straight build, a touch firmer than the prior +73 Bcf). The crude-inventory feed
  (743.3 Mb, week ending 2026-06-19), the spot crude benchmarks (WTI $81.36 / Brent $81.00) and
  the EU/German pump panel carried no new reporting week and were held. Updated the at-a-glance,
  storage and reading sections around the advancing gas refill; the tight-stocks / falling-price
  oil divergence held ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]],
  [[fuel-prices]]).
- 2026-06-30 — daily-ingest flowback (2026-W27): an honest flat cycle. The live 2026-06-30
  WorldMonitor pull carried no new reporting week in any of the four feeds — EU gas storage
  (2,835 Bcf, week ending 2026-06-19), crude inventories (743.3 Mb, week ending 2026-06-19), the
  spot crude benchmarks (WTI $81.36 / Brent $81.00) and the EU/German pump panel (German diesel
  €1.87, E5 €1.944) were byte-identical to the 2026-06-26 ingest, only the retrieval timestamp
  moved. Figures held with no fabricated movement; the brief's `week` and `updated` were advanced
  so the freshness gate records that the latest L1 day was absorbed ([[natural-gas-storage-eu]],
  [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-07-02 — weekly synthesis (2026-W27): absorbed the 2026-07-01 and 2026-07-02 ingest days —
  a three-feed movement cycle. The crude-inventory feed advanced a fresh reporting week to
  734.0 Mb for the week ending 2026-06-26 (−9.3 Mb w/w, the eleventh straight draw and the
  smallest of the run). The spot benchmarks fell a second consecutive leg to WTI $73.59 (−9.6%)
  and Brent $73.63 (−9.1%), roughly 20% below mid-June in two steps. The road-fuel panel turned
  broadly lower on its 2026-06-29/07-01 observations — German diesel €1.763 (−7.1%), E5 €1.90
  (−3.7%), US diesel −10.4% / gasoline −7.6%, with nearly every EU market down. EU gas storage
  carried no new reporting week and was held at 2,835 Bcf. Rewrote the at-a-glance, inventory,
  price and reading sections around the extending tight-stocks / falling-price divergence now
  reaching the pump ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]],
  [[natural-gas-storage-eu]]).
- 2026-07-13 — weekly synthesis (2026-W29): absorbed the 2026-07-03 through 2026-07-13 ingest
  days after an 11-day curator gap — a three-feed movement cycle. The crude-inventory feed
  advanced a fresh reporting week to 730.8 Mb for the week ending 2026-07-03 (−3.2 Mb w/w, the
  twelfth straight draw and the smallest of the run). EU gas storage advanced two reporting weeks
  to 2,983 Bcf (+87 Bcf to 2,922 Bcf for 2026-06-26, then +61 Bcf for 2026-07-03 — the eleventh
  and twelfth straight builds). The spot benchmarks fell a third consecutive leg to WTI $70.48
  (−4.2%) and Brent $69.70 (−5.3%), Brent under $70 for the first time since the brief began. The
  road-fuel panel carried no new observation week (German diesel €1.763, E5 €1.90, still the
  2026-06-29 reading) and was held. Rewrote the at-a-glance, inventory, price and reading sections
  around the extending tight-stocks / falling-price divergence ([[crude-oil-inventories]],
  [[natural-gas-storage-eu]], [[energy-prices]], [[fuel-prices]]).
- 2026-07-15 — daily-ingest flowback (2026-W29): a pump-side movement cycle. The road-fuel panel
  advanced to its 2026-07-06 observations (pulled 2026-07-14) and the prior broad decline reversed
  unevenly — German diesel +9.2% w/w to €1.928/L and E5 +8.15% to €2.058/L, Poland ~+13.5% on both
  fuels, Greek diesel +8.9%, against Sweden −12.5%/−13.9% and the US easing ~−2%; Brazil and New
  Zealand failed this pull and are recorded absent. EU gas storage (2,983 Bcf), crude inventories
  (730.8 Mb, both week-ending 2026-07-03) and the spot benchmarks (WTI $70.48 / Brent $69.70)
  carried no new reporting week and were held. Rewrote the at-a-glance, price and reading sections
  around the pump rebound on a flat upstream ([[fuel-prices]], [[energy-prices]],
  [[crude-oil-inventories]], [[natural-gas-storage-eu]]).
- 2026-07-18 — daily-ingest synthesis (2026-W29): absorbed the 2026-07-16 and 2026-07-17 ingests —
  a three-feed upstream movement cycle. Crude inventories advanced a fresh reporting week to 726.2
  Mb for the week ending 2026-07-10 (−4.7 Mb w/w, the thirteenth straight draw). EU gas storage
  advanced to 3,024 Bcf (+41 Bcf w/w, the thirteenth straight build and the smallest add of the
  run). The spot benchmarks rebounded for the first time since the brief began — WTI $72.26 (+2.5%)
  and Brent $73.33 (+5.2%), Brent back above $70. The road-fuel panel carried no new observation
  week (still its 2026-07-06 readings) and was held. Rewrote the at-a-glance, inventory, price and
  reading sections around the narrowing tight-stocks / firming-price turn ([[crude-oil-inventories]],
  [[natural-gas-storage-eu]], [[energy-prices]], [[fuel-prices]]).
- 2026-07-21 — daily-ingest flowback (2026-W30): an honest flat cycle. The 2026-07-18, 07-19 and
  07-20 WorldMonitor pulls carried no new reporting week in any of the four feeds — EU gas storage
  (3,024 Bcf, week ending 2026-07-10), US crude inventories (726.2 Mb, week ending 2026-07-10), the
  spot crude benchmarks (WTI $72.26 / Brent $73.33) and the road-fuel panel (still its 2026-07-06
  readings) were byte-identical to the 2026-07-17 ingest apart from the retrieval timestamp. Figures
  held with no fabricated movement; `week` and `updated` advanced so the freshness gate records that
  the latest L1 day was absorbed ([[natural-gas-storage-eu]], [[crude-oil-inventories]],
  [[energy-prices]], [[fuel-prices]]).
- 2026-07-23 — daily-ingest synthesis (2026-W30): an oil-side movement cycle. The crude-inventory
  feed advanced a fresh reporting week to 723.1 Mb for the week ending 2026-07-17 (−3.0 Mb w/w, the
  fourteenth straight draw), and the spot benchmarks jumped a second, larger leg — WTI $80.77
  (+11.8%) and Brent $82.93 (+13.1%), up ~$8–10 each from the prior cycle's $72.26 / $73.33 and
  Brent back over $80 for the first time since the brief began. EU gas storage (3,024 Bcf, week
  ending 2026-07-10) and the road-fuel panel (still its 2026-07-06 readings) carried no new
  reporting week and were held. Rewrote the at-a-glance, inventory, price and reading sections
  around the fully-reversed tight-stocks / rising-price picture — price now climbing double-digits
  into a still-drawing inventory ([[crude-oil-inventories]], [[energy-prices]],
  [[natural-gas-storage-eu]], [[fuel-prices]]).
- 2026-07-24 — daily-ingest synthesis (2026-W30): a two-feed movement cycle. EU gas storage
  advanced a fresh reporting week to 3,056 Bcf for the week ending 2026-07-17 (+32 Bcf w/w, the
  fourteenth straight build and the smallest add of the current run, decelerating from +41 Bcf the
  prior week). The road-fuel panel advanced to 2026-07-13 observations showing a broad EU-wide pump
  rise — German diesel €2.015/L (+4.96% w/w), E5 petrol €2.101/L (+2.53% w/w), Sweden reversing
  its prior sharp fall to +6.82% / +4.42%, US modestly firmer (+4.76% diesel, +2.06% gasoline),
  New Zealand still absent. Crude inventories (723.1 Mb, week ending 2026-07-17) and spot
  benchmarks (WTI $80.77 / Brent $82.93) carried no fresh reporting week and were held. Rewrote
  the at-a-glance, inventory, price and reading sections around the symmetrical 14-build / 14-draw
  milestone and the pump catching up to the upstream rally ([[natural-gas-storage-eu]],
  [[fuel-prices]], [[crude-oil-inventories]], [[energy-prices]]).
- 2026-07-25 — daily-ingest flowback (2026-W30): an honest flat cycle. The 2026-07-25
  WorldMonitor pull carried no new data in any of the four feeds — EU gas storage (3,056 Bcf,
  week ending 2026-07-17), US crude inventories (723.1 Mb, week ending 2026-07-17), the spot
  crude benchmarks (WTI $80.77 / Brent $82.93) and the road-fuel panel (2026-07-13 observations)
  were byte-identical to the 2026-07-24 ingest apart from the retrieval timestamp. Figures held
  with no fabricated movement; `updated` advanced so the freshness gate records the latest L1 day
  was absorbed ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]],
  [[fuel-prices]]).
- 2026-07-30 — daily-ingest synthesis (2026-W31): absorbed the 2026-07-26 through 2026-07-30
  ingests after a five-day gap behind the live L1 — a three-feed movement cycle. US crude
  inventories advanced a fresh reporting week to 712.2 Mb for the week ending 2026-07-24
  (−11.0 Mb w/w, the fifteenth straight draw and much the largest of the run, from prior draws of
  −3.0 to −4.7 Mb). The spot benchmarks rallied a third consecutive leg — WTI $88.58 (+9.7%) and
  Brent $96.12 (+15.9%), Brent's larger move widening the Brent–WTI spread to ~$7.5. The road-fuel
  panel advanced to ~2026-07-20 observations, broadly higher — German diesel €2.158/L (+6.4%), E5
  €2.192/L (+3.66%), US diesel +7.05% / gasoline +3.79%, New Zealand absent. EU gas storage held
  at 3,056 Bcf (week ending 2026-07-17, +32 Bcf) — no fresh reporting week. Rewrote the
  at-a-glance, inventory, price and reading sections around the oil market tightening on both
  stocks and price ([[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]],
  [[natural-gas-storage-eu]]).
- 2026-07-31 — daily-ingest synthesis (2026-W31): a gas-side movement cycle. EU gas storage
  advanced a fresh reporting week to 3,084 Bcf for the week ending 2026-07-24 (+28 Bcf w/w, the
  fifteenth straight build and the smallest add of the run, decelerating from +32 Bcf). The
  crude-inventory feed (712.2 Mb, week ending 2026-07-24), the spot benchmarks (WTI $88.58 /
  Brent $96.12) and the road-fuel panel (~2026-07-20 observations) carried no new reporting week
  and were held from the 2026-07-30 synthesis. Updated the intro, at-a-glance, storage and
  reading sections around the decelerating fifteenth gas build against the carried oil picture —
  now fifteen gas builds against fifteen crude draws ([[natural-gas-storage-eu]],
  [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
- 2026-08-01 — daily-ingest flowback (2026-W31): an honest flat cycle. The 2026-08-01 WorldMonitor
  pull carried no new reporting week in any of the four feeds — EU gas storage (3,084 Bcf, week
  ending 2026-07-24), US crude inventories (712.2 Mb, week ending 2026-07-24), the spot benchmarks
  (WTI $88.58 / Brent $96.12) and the road-fuel panel (~2026-07-20 observations) were byte-identical
  to the 2026-07-31 ingest apart from the retrieval timestamp. Figures held with no fabricated
  movement; `updated` advanced so the freshness gate records the latest L1 day was absorbed
  ([[natural-gas-storage-eu]], [[crude-oil-inventories]], [[energy-prices]], [[fuel-prices]]).
