# Minor 2: Business Impact Analysis (slide 20 exercise), version 2

**Status:** working draft, 1 December 2026 (lecture 19), revised after the professor's clarifications in class.
The group still has to review it and check the values against the case PDF.

> **What is reconstructed and what is not**
>
> The slides (`TRG_Cyber_BCG cyberattack_2026_sildes.pdf`) and the case PDF are not in the repository yet. The
> table follows the professor's explanation in class (`../materiale/notes-19_lecture-19.txt` and the
> clarifications reported in §0).
> - Values marked **(prof)** were said in class from memory: about **3 days of stock of manufactured parts**,
>   about **6 days of raw material**, **penalties after 2 days**, **non-delivery after 3 days**, **+10–20 %
>   catch-up capacity**. Check them in the PDF.
> - Values marked **(group)** are our assumptions, to be discussed.
> - The numbers in `BIA_calculator.xlsx` (revenue, margin, €/day penalties, costs) are **placeholders**, not
>   case data.

---

## 0. What the professor asked (lecture 19, slide 20)

1. **One generic scenario, cause-independent:** *"How long can your different functions stop? It doesn't matter
   if it's DDoS or an earthquake."*
2. **One column per function:** the impact if **only that function** is disrupted, with everything else working.
   *"In the assembly column you estimate the impact if assembly is disrupted."*
3. **Stocks act as buffers:** if manufacturing stops, assembly carries on with the parts in stock (≈ 3 days),
   so the impact **does not start after 1 hour**. *"It's not like you lose 50k every hour."*
4. **Short disruptions are recovered with catch-up production:** with +20 % capacity, 1 lost day is recovered
   in 5 days, with **no lost sales and no penalties**. Only a small catch-up cost.
5. **Contractual penalties after about 2 days, non-delivery (lost sales) after about 3 days.**
6. **Combinations:** if you lose the OT system you lose manufacturing **and** assembly together, but the
   impact is **not double**. Think about which costs you actually incur in each category.
7. **Time scale is free:** extend it to 10/14/15/21 days if needed.
8. **Single event or 10 years:** *"Maybe it's better to estimate the single event impact … it could be easier."*
9. **Simplify and explain:** state the assumptions one by one ("we consider this, this and this"), with notes
   on the table or paragraphs underneath.

---

## 1. Approach and assumptions (to put in the report)

**Chosen frame: single event.** Following the professor's suggestion, we estimate the impact of **one
disruption** of duration *d*. The 26 M€ over 10 years is only used as an optional cross-check (§5).

**Simplifying assumptions (one by one):**

| # | Assumption | Source |
|---|---|---|
| A1 | Each column = **only** that function is unavailable; all other functions and suppliers work normally | prof |
| A2 | Time in **working days**; the disruption starts with stocks at their normal level | group |
| A3 | Stocks: manufactured parts ≈ **3 d** (cover assembly), raw material ≈ **6 d** (cover manufacturing), finished goods ≈ **0 d** (to check) | prof / group |
| A4 | Lost production is **recovered** after the restart at **+20 %** capacity → catch-up time = lost days / 0.20 (1 d → 5 d) | prof |
| A5 | As long as deliveries stay on time (the buffer covers them) there are **no penalties and no lost sales**, only the catch-up cost | prof |
| A6 | Once deliveries stop: **contractual penalties** start after **2 d** of delay; after **3 d** we have **non-delivery** = lost sales (margin lost) | prof |
| A7 | Penalties escalate after *k* days (a long disruption costs more than several short ones) | lecture 19 / group |
| A8 | Web and phone orders are lost **directly** while the channel is down (customers go elsewhere). Stocks do not help sales | group |
| A9 | Combinations (OT, IT, electricity) are **not the sum** of the single functions: the same missed deliveries are penalised once; only the catch-up and restore costs add up | prof |
| A10 | Losses are valued at **contribution margin**, not revenue (fixed costs are paid anyway) | group |
| A11 | Reputational damage is assessed qualitatively and not converted into € | group |
| A12 | Not modelled: a second event during the catch-up period (stocks not yet rebuilt), supplier/customer reactions beyond penalties, partial capacity | group (stated as a limit) |

**Cost categories (for each column, "which costs do you have?"):**

| Code | Category | When it appears |
|---|---|---|
| **CU** | Production catch-up (overtime, extra shifts at +20 %) | from the first hour of lost production, but small |
| **PEN** | Contractual penalties (50 % of orders) | deliveries late by more than 2 d |
| **LS** | Lost sales (margin) | non-delivery after 3 d; for web/phone, straight away |
| **OTH** | Other: express shipping, manual workarounds, restoring IT/OT | depends on the function |
| REP | Reputation (qualitative only) | web outage visible to customers, repeated delays |

---

## 2. BIA table: impact of one disruption over time

**Qualitative scale:**
**L** = only catch-up/minor costs, no effect on customers;
**M** = deliveries late within the grace period, first penalties, some orders lost;
**H** = non-delivery / lost sales, escalating penalties, the tolerable loss of one event exceeded.
**MTPD** = the first duration with **H** (lectures 12 and 14). In brackets: the main cost categories.
Layout as on slide 20: **one column per function**, rows = disruption length.

### 2a. Core value chain (disruption of one function at a time)

| Disruption | **Manufacturing** | **Assembly** | **Shipping / logistics** | **Procurement (raw material)** |
|---|:-:|:-:|:-:|:-:|
| 1 h | L (CU, negligible) | L (CU) | L (none: ships later) | L (none) |
| 6 h | L (CU) | L (CU) | L (OTH) | L (none) |
| 1 d | L (CU, 5 d catch-up) | **M** (CU; deliveries 1 d late) | **M** (deliveries 1 d late, OTH) | L (none) |
| 2 d | L (CU, 10 d catch-up) | M (CU; at the edge of the grace period) | M (OTH) | L (none) |
| 3 d | M (CU; **parts stock used up**) | **H** (PEN + LS) | **H** (PEN + LS) | L (raw stock half used) |
| 5 d | M (deliveries 2 d late: at the edge of the grace period) | H | H | L |
| 7 d | **H** (PEN + LS) | H | H | M (manufacturing stopped at day 6, CU) |
| 10 d | H | H | H | M (deliveries slipping at day 9) |
| 14 d | H | H | H | **H** (PEN + LS) |
| 21 d | H | H | H | H |
| **MTPD** | **≈ 6 d** | **≈ 3 d** | **≈ 3 d** | **≈ 12 d** |
| **RTO (proposal)** | **≤ 3 d** (= parts stock) | **≤ 1 d** | **≤ 1 d** (alternate carrier) | **≤ 6 d** (= raw material stock) |

Notes:
- **Manufacturing:** for 3 days assembly runs on the parts in stock, so customers notice nothing. The only
  cost is catching up the lost production (1 d lost → 5 d at +20 %). Deliveries start slipping on day 3.
  Penalties start on day 5 (3 + 2) and lost sales on day 6 (3 + 3). Hence an MTPD of about 6 d. The RTO is
  set to the parts stock (3 d) so that no delivery is missed. **The stock decouples manufacturing from
  assembly.** That is why the two columns have different MTPDs.
- **Assembly:** no stock helps (unless the PDF gives a finished-goods stock). Deliveries stop straight away:
  penalties after 2 d, lost sales after 3 d. The most time-critical function together with shipping.
- **Shipping:** goods are produced and stored, so there is no catch-up cost. But deliveries stop: same
  timing as assembly. Mitigation: an alternate logistics provider.
- **Procurement:** two buffers in series, raw material (6 d) then parts (3 d). Deliveries slip on day 9,
  penalties on day 11, lost sales on day 12. Least critical of the chain. The RTO (≤ 6 d) avoids stopping
  manufacturing at all.
- **External parts for assembly:** the same logic applies with their own stock level (check the PDF).
  Without stock, the column behaves like assembly.

### 2b. Sales channels and support functions

| Disruption | **Web shop (25 %)** | **Phone sales (25 %)** | **Contractual order mgmt (50 %)** | Administration | Marketing |
|---|:-:|:-:|:-:|:-:|:-:|
| 1 h | L (customers retry) | L | L | L | L |
| 6 h | L/M (LS) | L | L | L | L |
| 1 d | **M** (LS, REP) | L (fallback: mobiles/e-mail) | L (schedules known) | L | L |
| 2 d | M | M (LS) | L | L | L |
| 3 d | **H** (LS + REP) | M | M (planning stops, deliveries at risk) | L | L |
| 5 d | H | M | M (PEN) | L | L |
| 7 d | H | **H** | **H** | L | L |
| 14 d | H | H | H | M (invoicing, cash flow) | M |
| 21 d | H | H | H | **H** (payroll, tax deadlines) | M |
| **MTPD** | **≈ 3 d** | **≈ 7 d** | **≈ 7 d** | **≈ 21 d** | **> 21 d** |
| **RTO** | **≤ 1 d** | ≤ 3 d | ≤ 3 d | ≤ 10 d | ≤ 21 d |

Notes: for the sales channels the **stock is irrelevant**, because the loss is the order that never arrives.
The web shop loses sales from the first hours and is the most exposed (customers find alternatives online,
and the outage is visible). Contractual order management can keep going for a couple of days on schedules
that are already known.

### 2c. Combinations (shared resources): not the sum

| Disruption | **OT (manufacturing + assembly)** | **IT / ERP** (orders, planning, shipping docs, web) | **Electricity (whole site)** |
|---|:-:|:-:|:-:|
| 1 h | L (CU on 2 stages) | L | L (CU, restart) |
| 6 h | L | M (web LS) | L |
| 1 d | M (deliveries late, double CU) | M | M |
| 2 d | M | M | M |
| 3 d | **H** (PEN + LS **as for assembly**, not double) | **H** | **H** |
| **MTPD** | **≈ 3 d** | **≈ 3 d** | **≈ 3 d** |
| **RTO** | **≤ 1 d** | **≤ 1 d** | **≤ 1 d** (generator/UPS for critical loads) |

Why it is **not double**: if OT stops both manufacturing and assembly, the parts stock is useless (no one is
assembling), so the timing is the **assembly** timing. The penalties and lost sales are the same, because the
missed deliveries are the same. What increases is the **catch-up** (two stages to recover, possibly longer) and
the **restore** cost of the OT systems. The same reasoning applies to IT (web + orders + documents) and to
electricity (everything on site).

---

## 3. Financial impact (calculator)

`BIA_calculator.xlsx` turns the assumptions into € for **each column and each duration**:

```
lost production days  = max(d − production onset, 0)          (onset: 0, or raw stock for procurement)
CU  = catch-up cost/day × stages × lost production days         (catch-up time = lost days / 20 %)
slip = max(d − buffer, 0)                                       (buffer: parts 3 d, FG 0 d, raw+parts 9 d)
PEN = p1 × min(slip − 2, k) + p2 × max(slip − 2 − k, 0)         (only if > 0)
LS  = daily margin × max(slip − 3, 0)                           (non-delivery)
    + daily web margin × % lost × d  (web)  + daily phone margin × % lost × d  (phone)
OTH = extra cost/day × d + one-off restore cost
L(d) = CU + PEN + LS + OTH
```

- Sheet `LossTable`: the slide-20-style table in € (rows 1 h … 21 d × 12 columns), plus a breakdown by
  category.
- Sheet `Results`: the **financial MTPD** (longest duration whose loss stays within the tolerable loss of one
  event, a group choice: 3 M€ placeholder, the professor's example), the qualitative MTPD, the final MTPD
  (the minimum of the two), an RTO < MTPD check, and the catch-up time.
- With the placeholders, the curve already has the expected shape: **manufacturing costs almost nothing for
  the first 3 days**, then jumps. Assembly and shipping jump on day 3. The combinations do not add up.
  Replace the yellow values with the PDF data before using any number.

---

## 4. Ranking and recovery priority

| Priority | Functions / resources | MTPD | RTO |
|---|---|:-:|:-:|
| **1** | Assembly, shipping, web shop; shared resources **OT, IT/ERP, electricity** | ≈ 3 d | ≤ 1 d |
| **2** | Manufacturing (protected by the 3 d parts stock) | ≈ 6 d | ≤ 3 d |
| **3** | Phone sales, contractual order management | ≈ 7 d | ≤ 3 d |
| **4** | Procurement (protected by the 6 + 3 d stock) | ≈ 12 d | ≤ 6 d |
| 5 (not in BCP) | Administration, marketing | ≥ 21 d | ≤ 10–21 d |

**RPO (data):** ERP orders/production ≤ 4 h (≤ 24 h if the case only allows daily backups); web orders ≤ 1 h;
OT = last validated configuration. Backups must be **offline/immutable**, because ransomware also targets
backups.

**Key messages for the strategy (Thursday):**
- The most effective investment is the one that **shortens the disruption** of IT/OT and of the
  assembly→shipping link to **≤ 1 day**. Below that threshold the company only pays catch-up costs.
- **Stocks are a BC solution** in their own right: the 3 d parts stock already protects manufacturing. More
  finished-goods stock would protect assembly and shipping too (compare its cost with the penalties avoided).
- The single logistics provider (inbound + outbound) is a single point of failure → an alternate carrier.

---

## 5. Optional: 10-year view (only if needed)

The professor suggested the single event as the easier route. If we want to use the 26 M€ over 10 years
anyway: each event uses part of the budget (26 → 23 after a 3 M€ event …). The calculator shows how many
RTO-length events fit in the budget (`Results`, column K). Penalties grow with duration, so many short
events cost less than one long one. That is one more reason to invest in a short RTO. Another point for the
discussion: an event during the **catch-up** period (stocks not yet rebuilt) hits harder, which is where the
event frequencies in the case come in.

---

## 6. Paragraph for the report (draft)

> We performed the BIA on a single, cause-independent disruption scenario: for each business function we
> estimated the impact if only that function is unavailable for a period from 1 hour to 21 working days,
> and for three shared resources (OT, IT/ERP, electricity). The analysis takes into account the stocks
> (3 days of manufactured parts, 6 days of raw material), the possibility of recovering lost production at
> +20 % capacity, contractual penalties after 2 days of late delivery and lost sales after 3 days of
> non-delivery. Short disruptions only cause catch-up costs. Thanks to the parts stock, manufacturing has an
> MTPD of about 6 days, while assembly, shipping and the web shop (no buffer) have an MTPD of about 3 days and
> an RTO of 1 day. Combined disruptions are not additive: the missed deliveries, and therefore the penalties,
> are the same, while catch-up and restore costs increase. The assumptions and their limits are listed in
> §1; the values are summarised in the calculator.

---

## 7. Theory sources (Cyber-Appunti repo)

- Lecture 12 (`TRG/lecture 12/notes/lecture-12.tex`): MTPD, RTO, RPO, impact types, critical resources,
  business RTO vs IT RTO, minimum acceptable capacity, "do nothing".
- Lecture 14 (`TRG/lecture 14/material/transcription-14.txt`): impact × time matrix, MTPD = first H, a BIA
  independent of the threat.
- Lecture 18 (`TRG/lecture 18/material/transcription-18.txt`): dependencies and cascading effects, game
  introduction.
- Lecture 19 (`../materiale/notes-19_lecture-19.txt` + the in-class clarifications reported in §0).
