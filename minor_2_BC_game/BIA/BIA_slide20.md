# Minor 2: Carware Business Impact Analysis (slide 20), version 3

**Status:** draft, 1 December 2026. Built on the case `../materiale/Story_Carware_cyber_2026.pdf` (§4, Tables 3–4),
the slides `../materiale/TRG_Cyber_BCG cyberattack_2026_sildes.pdf` (slide 20) and the professor's explanation in
class (`../materiale/notes-19_lecture-19.txt`). The group still has to review it.

**Files**
- `BIA_carware_slide20.xlsx`: sheet **`Prof_method_2026`** = the table computed with the **professor's formulas**
  (reverse-engineered from last year's solution, live formulas, §3b); sheet `BIA_slide20` = the slide 20 table filled in, the sensitivity analysis on
  penalties (`BIA_alt_order60`), the assumptions (`Assumptions`) and an hourly example (`Trace_Assembly_2d`).
- `bia_sim.py`: the hourly simulation that computes every cell (`python3 bia_sim.py`), with the rules commented
  line by line. `make_xlsx.py` regenerates the Excel file.

---

## 1. What slide 20 asks

Fill in, for each activity and each disruption length (1 h → 14 days), the **direct financial impact of one
disruption**. Then classify it on the case scale and derive the **MTPD** (and from that the RTO).

| Row in the slide | Impact types |
|---|---|
| Manufacturing | Non-delivery, Contractual penalties, Production recovery, TOTAL |
| Assembly | Non-delivery, Contractual penalties, Production recovery, TOTAL |
| IT system | Online sales |
| OT system | Manufacturing & Assembly |
| Full disruption (IT+OT) | all of them |

**Severity scale (case Table 4):** 0 = no loss · **Low** ≤ 13 M€ (absorbed with an effort from management) ·
**Medium** 13–26 M€ (extraordinary involvement of management) · **High** > 26 M€ (requires a change of strategy).
This is where the professor's "26 million" comes from: it is the **High threshold of a single event**.

---

## 2. Approach (to explain in the report)

**Single event, independent of the cause.** As the professor suggested ("maybe it's better to estimate the single
event impact"), each row describes **one** disruption in which **only that activity** is unavailable (0 %) for
*d* hours and then comes back at 100 %. The cause is not modelled, so there is no partial RLO, no data loss and no
physical damage. That belongs to the threat analysis. The case itself excludes integrity losses from this table
(p. 9: they "cannot be estimated at this stage").

**Hourly calculation, like the BCG simulator** (p. 2: "hourly steps"). Every hour:
1. new orders come in: contractual 25 k€/h, phone 12.5 k€/h, web 12.5 k€/h (orders worth 50 k€/h in total, 24/7);
2. web and phone orders waiting for more than **3 days** are cancelled → **non-delivery**;
3. assembly (assemble-to-order: assembled = shipped) serves **first the contractual backlog**, then the others.
   It runs at **+20 %** while there is a backlog and needs internal parts in stock;
4. contractual orders shipped with a delay **> 2 / 5 / 10 days** pay **20 / 50 / 80 %** of their value →
   **penalties**;
5. manufacturing tops the internal-parts stock back up to its 3-day level, at **+20 %** when it is below it;
6. every hour above the nominal rate costs **1,000 €** for manufacturing and 1,000 € for assembly →
   **production recovery**.

The calculation runs until backlog and stocks are back to normal. A worked example is in the
`Trace_Assembly_2d` sheet.

### Data from the case

| Data | Value | Source |
|---|---|---|
| Value of orders | 50 k€/h (≈ 400 M€/year), continuous 24/7 operation | p. 4, p. 9, slide 10 |
| Order mix | 50 % contractual (never cancelled), 25 % phone, 25 % web | p. 6–7, slide 5 |
| Penalties (contractual only) | delay > 2 d: 20 %; > 5 d: 50 %; > 10 d: 80 % of the order value | p. 6, slide 11 |
| Non-delivery | web/phone orders not shipped within 3 days → cancelled, no penalty | p. 6–7, slide 11 |
| Web shop down | web orders cannot be placed and are lost for good | p. 7 |
| Phone orders | taken from home even during a disruption | p. 3 |
| Stocks (current level) | internal parts **3 d** (capacity 6 d), external parts **3 d** (cap. 6 d), raw material **5 d** (cap. 10 d), **no finished goods** (ATO) | p. 3, p. 5 |
| Production recovery | manufacturing and assembly up to **+20 %**, **+1,000 €/h** each while above nominal | p. 14–15, slide 16 |
| Priority after a disruption | all capacity goes to the contractual backlog first | p. 15 |

> Note: in class the professor remembered "about 6 days of raw material". The PDF gives a **current level of 5 days**
> (capacity 10). It does not affect this table, because suppliers and inbound logistics are not disrupted here.

### Our assumptions (to be stated one by one, as the professor asked)

| # | Assumption | Why |
|---|---|---|
| A1 | One activity at a time at 0 %, then straight back to 100 % | generic BIA scenario (lecture 19) |
| A2 | No data loss, no physical damage, no partial RLO | these depend on the threat, not the BIA (case p. 9) |
| A3 | Raw material and external parts are always replenished | suppliers and logistics not disrupted (case p. 8, slide 6) |
| A4 | When assembly is down, manufacturing keeps producing into the spare storage (up to 6 d) | the case describes this use of the warehouse (p. 5) |
| A5 | Delay = shipping hour − order hour (normally 0: assembly is "negligible", same day) | p. 3 |
| A6 | Penalty brackets **not cumulative**: the delay of each delivery sets one rate, applied to the **value of the late delivery** | the natural reading of "penalty in case of delay in delivery". Alternative in §5 |
| A7 | IT row = web sales only (phone from home, administration produces no direct losses) | it is the only impact type the slide gives for IT. The IT→OT link (ERP→MES) is in the "Full" row |
| A8 | Losses = **order value** (not margin) | the case defines non-delivery and missed sales as lost orders (p. 9) |

---

## 3. Slide 20 table, filled in (k€, main reading)

| Activity | Impact type | 1h | 3h | 6h | 12h | 1 d | 2 d | 3 d | 5 d | 7 d | 14 d | *21 d* | **MTPD** |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|:-:|
| **Manufacturing** | Non-delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 300 | 2,350 | 9,550 | 16,750 | |
| | Contractual penalties | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 415 | 4,029 | 9,789 | |
| | Production recovery | 5 | 15 | 30 | 60 | 120 | 240 | 365 | 785 | 855 | 1,095 | 1,335 | |
| | **TOTAL** | 5 | 15 | 30 | 60 | 120 | 240 | 365 | 1,090 | 3,620 | 🟨 14,674 | 🟥 27,874 | **≈ 20 d** |
| **Assembly** | Non-delivery | 0 | 0 | 0 | 0 | 0 | 250 | 1,280 | 3,340 | 5,400 | 12,600 | 19,800 | |
| | Contractual penalties | 0 | 0 | 0 | 0 | 0 | 0 | 201 | 613 | 1,636 | 6,464 | 12,224 | |
| | Production recovery | 9 | 27 | 55 | 110 | 220 | 390 | 404 | 472 | 540 | 780 | 1,020 | |
| | **TOTAL** | 9 | 27 | 55 | 110 | 220 | 640 | 1,885 | 4,425 | 7,576 | 🟨 19,844 | 🟥 33,044 | **≈ 17 d** |
| **IT system** | Online sales | 13 | 38 | 75 | 150 | 300 | 600 | 900 | 1,500 | 2,100 | 4,200 | 6,300 | **≈ 87 d** |
| **OT system** | Manufacturing & Assembly | 10 | 30 | 60 | 120 | 240 | 680 | 1,945 | 4,485 | 7,636 | 🟨 19,904 | 🟥 33,104 | **≈ 17 d** |
| **Full (IT+OT)** | all | 21 | 62 | 121 | 240 | 480 | 1,061 | 2,153 | 4,485 | 7,636 | 🟨 19,904 | 🟥 33,104 | **≈ 17 d** |

Cells with no symbol are Low (≤ 13 M€). 🟨 = Medium. 🟥 = High. The "21 d" column (and 28 d in the Excel file)
extends the slide's scale, as the professor allowed: with these data no row reaches High within 14 days.
**MTPD** = when the loss of the single event exceeds **26 M€** (High). It is computed hour by hour in the
simulation: manufacturing 481 h, assembly 415 h, OT/Full 414 h, IT 2,080 h (26 M€ / 12.5 k€/h). **Medium**
starts at: manufacturing 13.1 d, assembly/OT/Full 10.4 d, IT 43 d.

### 3b. Comparison with the professor's solution from last year (same exercise, same data)

Last year's solution slide (same data: 50 k€/h, 25 % online, 20/50/80 % penalties, cancellation after 3 days,
+20 %, 1,000 €/h; thresholds 2/10 M€) is reproduced **exactly** by these formulas (h = hours of disruption):

| Row | Professor's formula | Example (5 days = 120 h) |
|---|---|--:|
| Non-delivery | 50 k€/h × max(h − 72, 0): every order beyond 3 days is lost | 2.4 M€ |
| Contractual penalties | rate(h) × 25 k€/h × h, with rate = 20 % from 2 d, 50 % from 5 d, 80 % from 10 d | 1.5 M€ |
| Production recovery (manuf. + assembly) | 2 × 1,000 €/h × 5 × (0.5·h + 0.5·min(h, 72)): contractual orders all recovered, the others only for the last 3 days | 0.96 M€ |
| IT, online sales | 12.5 k€/h × h | 1.5 M€ |
| OT | non-delivery + penalties | 3.9 M€ |
| Full (IT+OT) | non-delivery + penalties + recovery + online | 6.36 M€ |

The values go in **each cell in €, coloured by severity level**. The MTPD is given **in hours** (e.g. "227h
(9d11h)") at the point where the loss passes the **High** threshold. Last year that was 10 M€. This year it is
**26 M€**.

**Same method with this year's thresholds** (sheet `Prof_method_2026`, live formulas), compared with our simulation:

| | 2 d | 3 d | 5 d | 7 d | 14 d | 15 d | 21 d | MTPD prof's method | MTPD our simulation |
|---|--:|--:|--:|--:|--:|--:|--:|:-:|:-:|
| Manufacturing (with 3-d stock) | 0 | 0 | 0.24 | 1.68 | 🟨 14.9 | 🟨 16.6 | 🟥 26.6 | 495 h (20d15h) | 481 h (20d1h) |
| Assembly | 0.24 | 0.36 | 3.9 | 6.9 | 🟨 19.9 | 🟨 21.6 | 🟥 31.7 | 423 h (17d15h) | 415 h (17d7h) |
| IT (online sales) | 0.6 | 0.9 | 1.5 | 2.1 | 4.2 | 4.5 | 6.3 | 2081 h (86d17h) | 2080 h |
| OT | 0.24 | 0.36 | 3.9 | 6.9 | 🟨 19.9 | 🟨 21.6 | 🟥 31.7 | 423 h (17d15h) | 414 h (17d6h) |
| Full (IT+OT) | 1.32 | 1.98 | 6.36 | 10.2 | 🟥 26.2 | 🟥 28.3 | 🟥 40.9 | **335 h (13d23h)** | 414 h (17d6h) |

(M€.) **Same order of magnitude and nearly the same MTPD.** The differences come from deliberate choices:

| Point | Professor's method (simplified) | Our simulation |
|---|---|---|
| Penalties | rate of the **total** length × all contractual orders in the period | delay of **each** delivery (higher only for the orders that are actually late) |
| Non-delivery | all orders (50 k€/h) beyond 3 days | only web/phone (contractual orders cannot be cancelled, case p. 6), but includes the cancellations that happen **during the catch-up** (the queue behind the contractual priority) |
| Manufacturing | last year identical to assembly; this year he asked to use the 3-d stock → we shift it by 72 h | the stock is modelled hour by hour |
| Full (IT+OT) | simple sum: web orders are counted twice (missed + non-delivered) | no double counting → equals OT after 5 days |

**What to put in the report:** the `Prof_method_2026` table is the most direct reply to the exercise (simple
formulas, easy to explain, consistent with what the professor showed). It already includes this year's change
on manufacturing. The simulation can go in as a **check**: it gives the same MTPD within ±3 % for
manufacturing/assembly/OT/IT. On the Full row the gap comes from the double counting.

---

## 4. How to read each row (explanation for the report)

**Manufacturing.** For 3 days, assembly carries on with the **3 days of internal parts** in stock, so customers
notice nothing. The only cost is the **catch-up**: every lost hour needs 5 hours at +20 % (1 h × 1,000 € × 5 =
5 k€; 1 day = 120 k€; 3 days = 360 k€). This is exactly the professor's example ("it's not like you lose 50k every
hour"). After 3 days assembly stops for lack of parts. The backlog then grows, and when production restarts the
contractual orders take priority. Web and phone orders exceed 3 days and are cancelled. From about the fifth day
the first penalties appear.

**Assembly.** No stock protects it (assemble-to-order, no finished goods). **Up to 1 day**: only catch-up costs.
**At 2 days** the first non-deliveries appear, even though the outage is shorter than 3 days. On restart, the
+20 % capacity goes **first to the contractual backlog** (≈ 34 h to clear it). Meanwhile the oldest web/phone
orders pass the 3-day limit (sheet `Trace_Assembly_2d`). **From 3 days** there are also penalties (contractual
deliveries > 2 days late). Manufacturing does not stop: it fills the spare storage (6 days of capacity).

**IT system.** Only **missed web sales**: 12.5 k€/h, linear. No knee in the curve, no penalties. That is why the
MTPD is very long (≈ 87 days). IT matters indirectly: it carries orders to production (ERP → MES), and a real attack
hits IT and OT together → the "Full" row.

**OT system (manufacturing + assembly).** As the professor said, it is **not double**. The parts stock no longer
helps (assembly is down too), so non-delivery and penalties are **the same as for assembly**. Only the production
recovery cost goes up (both stages have to catch up). OT ≈ assembly + 40–60 k€.

**Full disruption (IT+OT).** For short outages it is OT **plus** the missed web sales (e.g. 1 day: 240 + 300 =
480 k€ against 240 k€). From about 5 days the total **equals OT**: web orders are lost either way, as missed sales
(website down) or as non-delivery (orders cancelled after 3 days). Again, the effects do not add up.

**General reading of the curve.** Up to about **1 day**, every disruption is cheap (≤ 0.5 M€: catch-up and some
web sales). Between **2 and 3 days** non-delivery and penalties kick in, and the curve **steepens sharply**. That is
the knee to stay ahead of. This confirms the professor's remark: several short disruptions cost much less than one
long one.

---

## 5. Sensitivity: what "penalty = % of the order value" means

The case says that contractual orders are **production orders covering 60 days** (p. 6). If the penalty were
calculated on the **whole 60-day order** (36 M€ of contractual orders) instead of on the late delivery, a single
delivery more than 2 days late would cost **7.2 M€**, then 18 M€ beyond 5 days and 28.8 M€ beyond 10 days.
Result (sheet `BIA_alt_order60`):

| | MTPD main reading | MTPD "60-day order" reading |
|---|:-:|:-:|
| Manufacturing | ≈ 20 d | **≈ 11.5 d** |
| Assembly / OT / Full | ≈ 17 d | **≈ 9 d** |
| IT | ≈ 87 d | ≈ 87 d |

We keep the per-delivery reading as the main one (it matches the professor's comment that "smaller disruptions will
have lower contractual penalties"). The alternative shows that **the MTPD depends strongly on how the contract is
read**. To be confirmed by e-mail with the professor, who invited questions.

---

## 6. From MTPD to RTO

The MTPD comes out long (9–20 days) because the 26 M€ threshold is high (≈ 22 days of total revenue). The RTO,
however, is set by the **shape of the curve**, not only by the MTPD. Getting close to the MTPD is never worth it,
because penalties and non-deliveries grow by millions per day.

| Activity | MTPD | **Proposed RTO** | Why | Current capability (cold site, case Table 9) |
|---|:-:|:-:|---|---|
| Manufacturing | ≈ 20 d | **≤ 3 d** | as long as the internal-parts stock lasts, the cost is only catch-up | ransomware: OT 4 d at 50 %, 10 d to 100 % → **gap** |
| Assembly | ≈ 17 d | **≤ 1 d** | non-deliveries start at 2 d (contractual priority) | ransomware: OT 4 d → **gap** |
| OT system | ≈ 17 d | **≤ 1 d** | as for assembly | DDoS 12 h ✓; ransomware 4 d (50 %) → **gap** |
| IT system | ≈ 87 d | **≤ 2 d** | linear loss of 0.3 M€/day; also needed to send orders to production | DDoS 24 h ✓; ransomware 2 d at 60 %, 5 d to 100 % → borderline |
| Full (IT+OT) | ≈ 17 d | **≤ 1 d** | the realistic ransomware scenario | **gap** |

**Message for the strategy (lecture 20):** the critical gap is **OT under ransomware** (4 days at 50 %, then 10
days to recover), well beyond the ~1-day knee. Candidate solutions in the case: OT backup (warm site 24 h at 75 %,
hot site 6 h), segmentation (ransomware does not reach OT), workarounds (8 h at 40 %), and **more internal-parts
stock** (it extends manufacturing's free window beyond 3 days). To be weighed against their cost and the
probabilities (ransomware 25 %/year, DDoS 40 %/year).

---

## 7. Limits

- The simulator also includes partial recovery (RLO), data loss (RPO), physical damage, fines (3 M€ for
  ransomware) and dependencies on electricity/logistics/maintenance. Our table deliberately leaves them out (generic
  BIA). That is why the simulator's baseline on slide 22 gives much higher per-attack losses (≈ 16.8 M€ for DDoS,
  27.4 M€ for ransomware).
- A second event during the catch-up period (stocks not yet rebuilt) is not modelled.
- Penalty brackets are treated as non-cumulative, and the reading of "order value" is uncertain (§5).

## 8. Theory sources

Lectures 12 and 14 (MTPD = first unacceptable level, RTO < MTPD, a BIA independent of the threat), lecture 18
(dependencies), lecture 19 (case and clarifications). Details in `../teoria/teoria_BC_BIA.md`.
