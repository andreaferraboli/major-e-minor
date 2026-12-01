---
title: "Carware BCM Serious Game: Part 1, Business Impact Analysis"
subtitle: "Technology Risk Governance 2026/27, Minor assignment 2 (draft for group review)"
date: "1 December 2026"
---

# 1. Purpose of this part

The BCM serious game asks the players, acting as Business Continuity Managers of **Carware**, to define a
business continuity (BC) strategy against cyber attacks and to test it in the BCG simulator. The game flow
(slides, p. 4) has two tasks for the players: **(4) the Business Impact Analysis** and **(9) the BC strategy**.
This document covers task 4, which is the exercise of slide 20 and Table 3 of the case. It estimates:

- the **direct financial impact** of a disruption of each Carware activity as a function of its duration;
- the **severity** of that impact on the scale given by the company;
- the **Maximum Tolerable Period of Disruption (MTPD)** of each activity;
- from these, the **Recovery Time Objectives (RTO)** that the strategy in Part 2 must achieve.

Sources: the case `Story_Carware_cyber_2026.pdf` (cited as "case p. x"), the slides
`TRG_Cyber_BCG cyberattack_2026_sildes.pdf` ("slide x"), the professor's explanation in lecture 19, and the
course theory of lectures 12 and 14. The numbers are in `BIA_carware_slide20.xlsx`, where every formula is
visible.

# 2. What matters about Carware for the BIA

| Element | Value | Source |
|---|---|---|
| Business | auto parts manufacturer, Assemble-To-Order (ATO): parts are assembled and shipped within 1 day of the order | case p. 3–4 |
| Operation | continuous, 24/7 | case p. 4, slide 8 |
| Revenue | ≈ 400 M€/year, modelled as a flat **50 k€/hour** | case p. 9, slide 10 |
| Order mix | **50 % contractual** (25 k€/h), **25 % offline/phone** (12.5 k€/h), **25 % online** (12.5 k€/h) | case p. 6–7, slide 5 |
| Contractual orders | never cancelled. Delay penalty: **> 2 days: 20 %, > 5 days: 50 %, > 10 days: 80 %** of the order value | case p. 6, slide 11 |
| Online/offline orders | **cancelled if not shipped within 3 days** (non-delivery), no penalty | case p. 6–7, slide 11 |
| Website down | online orders cannot be placed and are **never recovered** | case p. 7, slide 11 |
| Phone orders | can be taken from home during a disruption | case p. 3 |
| Stocks (current level) | internal parts **3 days** (max 6), external parts **3 days** (max 6), raw material **5 days** (max 10), **no finished goods** | case p. 3, p. 5 |
| Production recovery | manufacturing and assembly can run at **+20 %** until the backlog is cleared, at **+1,000 €/h each** | case p. 14–15, slide 16 |
| Priority after a disruption | all available capacity first clears the **contractual backlog** | case p. 15 |
| Severity scale | **Low** ≤ 13 M€, **Medium** 13–26 M€, **High** > 26 M€ ("requires a change of strategy") | case Table 4, slide 20 |

Activities analysed (rows of slide 20): **Manufacturing**, **Assembly**, **IT system**, **OT system**, and the
**Full disruption (IT+OT)**. Marketing & Sales and Administration are not separate rows. They can work from home
(case p. 3–4), and their loss-generating part, online order intake, is the IT row.

# 3. Method

## 3.1 One generic disruption, independent of its cause

Following the course (lectures 12 and 14) and the professor's indication in lecture 19, the BIA looks at
**impact, not threats**: *"How long can your different functions stop? It doesn't matter if it's DDoS or an
earthquake."* Each row is therefore **one single disruption** in which **only that activity** is unavailable for a
time *h* and then resumes at full capacity. Threat probabilities, partial recovery levels (RLO), data loss (RPO)
and physical damage depend on the attack. They belong to the vulnerability analysis and to the simulator (Part 2).
The case itself excludes integrity losses from this table (case p. 9).

We chose the **single-event** view, which the professor recommended as the simpler one. The 10-year view comes in
only in Part 2, through the expected cost formula of the simulator (case p. 21).

## 3.2 Impact categories

As defined by the case (p. 9) and slide 20:

- **Non-delivery**: orders that were issued but are lost because they could not be delivered in time.
- **Contractual penalties**: on late contractual deliveries (20/50/80 %).
- **Production recovery**: the extra cost of running manufacturing and assembly at +20 % to clear the backlog.
- **Online sales**: online orders missed while the website/IT is down.

Physical damages are **not** included, only loss of income (as in the professor's solution).

## 3.3 Time scale, severity, MTPD and RTO

- Time scale of slide 20: 1 h, 3 h, 6 h, 12 h, 1, 2, 3, 5, 7, 14 days. We added **15 days** (the case's Table 3)
  and **21 days**, because some rows reach High only after 14 days. The professor allowed this: *"if 14 days is
  not enough, then 21 … change the time scale as suits you"*.
- Each cell is shown in **€** and coloured by its **severity level** (Low/Medium/High).
- **MTPD** = the time after which the loss of the single disruption becomes unacceptable, i.e. exceeds the
  **High threshold of 26 M€**. It is computed hour by hour and given in hours and days, as in the professor's
  solution. The 26 M€ is a **threshold for one event**, not a budget over 10 years.
- **RTO** < MTPD: the target time to resume the activity at an acceptable level (lecture 12). It is set in §7
  from the shape of the loss curve, not only from the MTPD.

## 3.4 Formulas

We use the professor's formulas. Applied to his solution of the same exercise last year (same data, 10 M€ High
threshold), they reproduce his table exactly. *h* is the duration in hours.

| Row | Formula | Logic |
|---|---|---|
| Non-delivery | 50 k€/h × max(*h* − 72, 0) | orders can be recovered for 3 days, after that they are lost |
| Contractual penalties | rate(*h*) × 25 k€/h × *h* | rate = 20 % if *h* ≥ 48, 50 % if *h* ≥ 120, 80 % if *h* ≥ 240, applied to all contractual orders of the period |
| Production recovery (manuf. + assembly) | 2 × 1,000 €/h × 5 × (0.5·*h* + 0.5·min(*h*, 72)) | every lost hour needs 5 h at +20 %. Contractual orders are always recovered, the others only for the last 3 days |
| IT: online sales | 12.5 k€/h × *h* | lost for good while the website is down |
| OT | non-delivery + penalties | manufacturing and assembly stop together |
| Full (IT+OT) | non-delivery + penalties + recovery + online sales | everything stops |
| **Manufacturing (this year)** | same as assembly, with *h* replaced by max(*h* − 72, 0) | for 72 h assembly continues on the **3 days of internal parts** in stock (lecture 19: *"if you have stocks of parts, you can continue assembly"*) |

**Worked examples.**

- *Assembly, 5 days (h = 120):* non-delivery = 50k × 48 = **2.40 M€**; penalties = 50 % × 25k × 120 = **1.50 M€**.
  Total **3.90 M€**.
- *Manufacturing, 7 days (h = 168 → 96 h without parts):* non-delivery = 50k × 24 = **1.20 M€**; penalties = 20 %
  × 25k × 96 = **0.48 M€**. Total **1.68 M€**.
- *Production recovery, 1 hour:* 2 × 1,000 × 5 × 1 = **10 k€**. This is the professor's point that a short stop
  costs only the catch-up: *"it's not like you lose 50k every hour"*.
- *Full disruption, 7 days:* 4.80 + 2.10 + 1.20 + 2.10 = **10.2 M€**.

## 3.5 Assumptions

| # | Assumption |
|---|---|
| A1 | One activity at a time is fully unavailable (0 %) for *h* hours, then back to 100 % (generic BIA scenario). |
| A2 | No data loss, physical damage or partial capacity (these depend on the threat, Part 2). |
| A3 | Suppliers and inbound/outbound logistics work normally, so raw material and external parts never run out (case p. 8, slide 6). |
| A4 | When manufacturing stops, assembly continues for 72 h on the internal-parts stock. When assembly stops, nothing is shipped (no finished-goods stock). |
| A5 | Penalty brackets are not cumulative. The bracket is set by the length of the disruption and applied to the contractual orders of the period. |
| A6 | Non-delivery follows the professor's convention: everything beyond 3 days is lost. This is conservative, because the case says contractual orders are not cancelled (see the cross-check in §6). |
| A7 | IT row = online sales only. Offline orders are taken from home, and administration does not generate direct losses. |
| A8 | Losses are valued at order value (revenue), as the case defines non-delivery and missed sales. |

# 4. Results: the slide 20 table

Values in **M€** (k€ for short durations). 🟩 Low (≤ 13 M€), 🟨 Medium (13–26 M€), 🟥 High (> 26 M€), blank = no
impact. Each cell is coloured by its own value, as in the professor's solution.

| Activity | Impact type | 1h | 3h | 6h | 12h | 1 d | 2 d | 3 d | 5 d | 7 d | 14 d | 15 d | 21 d | **MTPD** |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|:-:|
| **Manufacturing** | Non-delivery | | | | | | | | | 🟩 1.20 | 🟩 9.60 | 🟩 10.80 | 🟨 18.00 | **495 h** |
| | Contractual penalties | | | | | | | | 🟩 0.24 | 🟩 0.48 | 🟩 5.28 | 🟩 5.76 | 🟩 8.64 | **(20d 15h)** |
| **Assembly** | Non-delivery | | | | | | | | 🟩 2.40 | 🟩 4.80 | 🟨 13.20 | 🟨 14.40 | 🟨 21.60 | **423 h** |
| | Contractual penalties | | | | | | 🟩 0.24 | 🟩 0.36 | 🟩 1.50 | 🟩 2.10 | 🟩 6.72 | 🟩 7.20 | 🟩 10.08 | **(17d 15h)** |
| **IT system** | Online sales | 🟩 12.5k | 🟩 37.5k | 🟩 75k | 🟩 150k | 🟩 0.30 | 🟩 0.60 | 🟩 0.90 | 🟩 1.50 | 🟩 2.10 | 🟩 4.20 | 🟩 4.50 | 🟩 6.30 | **2081 h (86d 17h)** |
| **OT system** | Manufacturing & Assembly | | | | | | 🟩 0.24 | 🟩 0.36 | 🟩 3.90 | 🟩 6.90 | 🟨 19.92 | 🟨 21.60 | 🟥 31.68 | **423 h (17d 15h)** |
| **Production recovery** | Manufacturing + Assembly | 🟩 10k | 🟩 30k | 🟩 60k | 🟩 120k | 🟩 0.24 | 🟩 0.48 | 🟩 0.72 | 🟩 0.96 | 🟩 1.20 | 🟩 2.04 | 🟩 2.16 | 🟩 2.88 | |
| **Full disruption (IT+OT)** | all categories | 🟩 22.5k | 🟩 67.5k | 🟩 135k | 🟩 270k | 🟩 0.54 | 🟩 1.32 | 🟩 1.98 | 🟩 6.36 | 🟩 10.20 | 🟥 26.16 | 🟥 28.26 | 🟥 40.86 | **335 h (13d 23h)** |

Totals per activity (the value compared with the threshold for the MTPD):

| Total (M€) | 1 d | 2 d | 3 d | 5 d | 7 d | 14 d | 15 d | 21 d |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Manufacturing | 0 | 0 | 0 | 🟩 0.24 | 🟩 1.68 | 🟨 14.88 | 🟨 16.56 | 🟥 26.64 |
| Assembly | 0 | 🟩 0.24 | 🟩 0.36 | 🟩 3.90 | 🟩 6.90 | 🟨 19.92 | 🟨 21.60 | 🟥 31.68 |
| OT system | 0 | 🟩 0.24 | 🟩 0.36 | 🟩 3.90 | 🟩 6.90 | 🟨 19.92 | 🟨 21.60 | 🟥 31.68 |
| IT system | 🟩 0.30 | 🟩 0.60 | 🟩 0.90 | 🟩 1.50 | 🟩 2.10 | 🟩 4.20 | 🟩 4.50 | 🟩 6.30 |
| Full (IT+OT) | 🟩 0.54 | 🟩 1.32 | 🟩 1.98 | 🟩 6.36 | 🟩 10.20 | 🟥 26.16 | 🟥 28.26 | 🟥 40.86 |

# 5. Interpretation, row by row

**Manufacturing.** For the first **3 days** a stop of manufacturing does not reach customers: assembly keeps
working on the 3 days of internal parts in stock. The only cost is the catch-up (+20 % for five times the length
of the stop), which is in the production-recovery row. After the stock runs out, the impact follows the same
curve as assembly, shifted by 3 days. Penalties start at 5 days (2 days without deliveries), and orders are lost
from 6 days. Manufacturing is therefore the **least time-critical production activity**: MTPD ≈ **20.6 days**.

**Assembly.** No stock protects assembly, because Carware is ATO and has no finished goods. Every hour without
assembly is an hour without shipments. Up to **1 day** only catch-up costs apply. **At 2 days** the 20 %
penalties on contractual orders start. **After 3 days** online/offline orders are cancelled and lost. From
5 days the 50 % penalty bracket makes the curve much steeper. MTPD ≈ **17.6 days**.

**IT system.** The only direct loss is the online sales that cannot be placed while the website is down:
12.5 k€/h, i.e. **0.3 M€ per day**. The curve is linear, with no penalties and no knee. IT therefore stays Low for
a month and the MTPD is very long (≈ **87 days**). This does not mean IT is unimportant. It carries orders to
production (ERP → MES, case p. 4–6), and a real attack hits IT and OT together, which is the Full row.

**OT system.** OT controls both manufacturing and assembly. If it stops, both stop, and the parts stock no longer
helps because assembly is down too. As the professor noted, the impact is **not double**: the missed deliveries
are the same as when only assembly stops, so non-delivery and penalties are equal to assembly's. What grows is the
production recovery (both functions must catch up, row "Production recovery"). MTPD ≈ **17.6 days**.

**Full disruption (IT+OT).** This is the realistic picture of a ransomware attack. All categories add up: lost
online sales from the first hour, recovery costs, then penalties and non-delivery. It is the first row to become
**High**, at ≈ **14 days** (10.2 M€ already at 7 days).

**Overall shape of the curves.** Every disruption shorter than **1 day** is cheap: at most 0.54 M€, mostly
catch-up and online sales. At **2 days** the penalties start, at **3 days** orders start to be lost, and at
**5 days** the penalty jumps to 50 %. Beyond that the loss grows by about **1.5–2 M€ per day**. This confirms the
professor's remark that several short disruptions cost much less than one long one. The **knee** of the curve is
between 1 and 3 days, and the strategy must keep recovery times before it.

# 6. Cross-check with an hourly simulation

The professor's formulas are a deliberate simplification. As a check, we wrote an **hourly simulation** of the
same rules (`bia_sim.py`). The BCG simulator also works in hourly steps (case p. 2). The simulation tracks the
order queue hour by hour:
- contractual priority after the restart;
- cancellation of each online/offline order 3 days after it was placed;
- the penalty of each contractual delivery according to its own delay;
- the internal-parts stock;
- the +20 % catch-up.

| MTPD (> 26 M€) | Professor's formulas | Hourly simulation | Difference |
|---|:-:|:-:|:-:|
| Manufacturing | 495 h (20.6 d) | 481 h (20.0 d) | −3 % |
| Assembly | 423 h (17.6 d) | 415 h (17.3 d) | −2 % |
| OT system | 423 h (17.6 d) | 414 h (17.3 d) | −2 % |
| IT system | 2081 h | 2080 h | 0 % |
| Full (IT+OT) | 335 h (14.0 d) | 414 h (17.3 d) | +24 % |

The two approaches agree within 3 % for every row except Full. The Full row differs because the simple sum counts
online orders twice: once as missed sales and once inside non-delivery. In the simulation an order that was never
placed cannot also be undelivered. Two further differences:
- **Non-delivery starts earlier in the simulation.** With assembly down for only 2 days, about 0.25 M€ of
  online/offline orders is already lost. After the restart the +20 % capacity first clears the contractual backlog,
  which takes about 34 h, and meanwhile the oldest online/offline orders pass the 3-day limit.
- **Penalties.** The simulation applies the rate to each late delivery rather than to all orders of the period.

The simple formulas are kept as the main result because they are transparent and match the method shown in class.
The simulation confirms that the MTPDs are robust.

**Sensitivity on the penalty base.** The case says contractual orders are production orders covering **60 days**
(case p. 6). If "% of the order value" meant the value of the **whole 60-day order** (36 M€), a single delivery
more than 2 days late would cost 7.2 M€. The MTPDs would then drop to about **9 days** (assembly/OT) and
**11.5 days** (manufacturing) (Excel sheet `BIA_alt_order60`). We keep the per-period reading, consistent with
the professor's solution. The interpretation could be confirmed with the professor.

# 7. From MTPD to RTO: requirements for Part 2

The MTPDs are long (14–21 days for production, about 87 days for IT) because the High threshold of 26 M€ equals
more than 3 weeks of total revenue. Recovering just before the MTPD would still cost over 20 M€ per event, so the
RTO must be set **before the knee of the curve**, where an outage still costs well under 1 M€.

| Activity | MTPD | **Required RTO** | Reason | Current capability with cold site (case Table 9) | Gap |
|---|:-:|:-:|---|---|:-:|
| Manufacturing | 20.6 d | **≤ 3 d** | until the parts stock runs out, the loss is only catch-up | ransomware: OT 96 h at 50 %, 10 d to 100 % | **yes** |
| Assembly | 17.6 d | **≤ 1 d** | penalties start at 2 d | ransomware: OT 96 h at 50 % | **yes** |
| OT system | 17.6 d | **≤ 1 d** | as assembly | DDoS: 12 h ✓ / ransomware: 96 h at 50 % ✗ | **yes** |
| IT system | 86.7 d | **≤ 2 d** | 0.3 M€/day of online sales, and IT feeds orders to production | DDoS: 24 h ✓ / ransomware: 48 h at 60 %, 5 d to 100 % | borderline |
| Full (IT+OT) | 14.0 d | **≤ 1 d** | the ransomware case: all costs add up | ransomware: 2–4 d, then partial capacity for days | **yes** |

**Main findings to carry into Part 2:**

1. The **critical activities** are **assembly and OT**: no buffer, and losses start after 2 days. Manufacturing is
   protected for 3 days by the internal-parts stock. IT matters mainly through the Full scenario.
2. **The largest gap is OT under ransomware**: the current cold site restarts OT only after 4 days and at 50 %,
   with full capacity after 10 days. That is well past the knee of the curve.
3. Options in the case that act on these gaps (to evaluate in Part 2 with costs and probabilities: ransomware
   25 %/year, DDoS 40 %/year):

   | Option | Effect | Cost |
   |---|---|--:|
   | OT backup, warm site | 24 h, 75 % | 350 k€ |
   | OT backup, hot site | 6 h, 100 % | 600 k€ |
   | IT/OT segmentation | ransomware does not reach OT | 200 k€ |
   | Workarounds / incident response plan | 8 h, 40 % | 300 k€ |
   | Ransomware prevention | probability −40 % | 400 k€ |
   | DDoS mitigation | 2 h | 400 k€ |
   | More internal-parts stock | extends manufacturing's 3-day buffer | €2k/100 m² |

# 8. Limits

- The table measures **direct loss of income only**. Physical damage, regulatory fines (3 M€ for ransomware), data
  loss and partial recovery are left to the simulator. For this reason the simulator's baseline example (slide 22)
  shows larger per-attack losses (≈ 16.8 M€ DDoS, 27.4 M€ ransomware).
- External services (electricity, logistics, maintenance) are assumed to work. Their MTPD is given by the case
  (10 days, case p. 14).
- A second disruption during the catch-up period, when stocks are not yet rebuilt, is not considered.
- The penalty base is open to interpretation (§6).

# 9. Theory references

- **Lecture 12** (BC analysis and solutions design): BIA as "the process of analysing the impact over time of a
  disruption" (ISO 22301); MTPD, RTO < MTPD, RPO; impact types; business RTO vs IT RTO; the "do nothing" option.
- **Lecture 14** (BIA exercise): impact × time matrix; MTPD at the first unacceptable level; the BIA is
  independent of the threat; consistent MTPDs for interdependent activities.
- **Lecture 18** (critical infrastructures): dependencies and cascading effects (electricity, logistics).
- **Lecture 19** (BCM serious game): case presentation and the professor's indications on the exercise.

# Annex: files

| File | Content |
|---|---|
| `BIA_carware_slide20.xlsx` → `Prof_method_2026` | the table of §4 with live formulas and severity colours. The stock cell can be set to 0 to reproduce last year's method |
| `BIA_carware_slide20.xlsx` → `BIA_slide20`, `BIA_alt_order60`, `Trace_Assembly_2d`, `Assumptions` | hourly simulation results, penalty sensitivity, hourly trace example, assumptions |
| `bia_sim.py`, `make_xlsx.py` | hourly simulation and Excel generator (`python3 bia_sim.py`) |
| `BIA_part1.pdf` | this document as PDF |
