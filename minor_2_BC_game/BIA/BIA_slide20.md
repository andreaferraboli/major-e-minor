# Minor 2: Business Impact Analysis (slide 20 exercise)

**Status:** working draft, 1 December 2026 (lecture 19). The group still has to review it and fill in the case numbers.

> **Read this first: what is reconstructed and what is not**
>
> The case PDF and the slides (`TRG_Cyber_BCG cyberattack_2026_sildes.pdf`, slide 20) are not in this
> repository or in Cyber-Appunti. This table was rebuilt from three sources:
> - the case description as reported in the lecture 19 notes (`../materiale/notes-19_lecture-19.txt`);
> - the BIA method from lectures 12 and 14 (impact over time → MTPD → RTO/RPO → critical resources);
> - what the professor said about slide 20 (single event or 10-year window, 26 M€, first event 3 M€).
>
> Every **qualitative** rating (L/M/H, MTPD, RTO) is a judgement we made from the case description. Change it
> wherever the PDF says something different. Every **number** (revenue, margin, penalties, buffers) must come
> from the case PDF. Those inputs are the yellow cells in `BIA_calculator.xlsx`. **No number in this file comes
> from the case unless it is marked as such.** To align the table with the official slide 20, put the PDF in
> `../materiale/`.

---

## 1. What the BIA has to produce (the exercise)

From the professor (lecture 19): *"Based on this, you do the business impact analysis. You estimate the
financial impact due to disruptions. You see which are the critical functions, and you try to estimate MTPD
and RTO."*

So the BIA has three outputs, and each one feeds a decision in the game:

| BIA output | Game decision it feeds (Thursday, lecture 20) |
|---|---|
| Financial impact per day of disruption, for each function | How much it is worth spending on BC solutions and insurance (investment vs. expected loss) |
| Critical functions and recovery priority | *Which* BC solutions to buy (backup IT, alternate supplier, generator, …) |
| MTPD and RTO (and RPO for data) | How to *calibrate* the parameters of each solution (e.g. how fast the backup has to restore) |

The company (from the case, as reported in the notes): it makes **aluminium car parts** on a single site in an
industrial area of central Italy. Sales channels: **50 % contractual orders** (steady), **25 % phone orders**,
**25 % web shop**. Business functions: manufacturing → assembly → shipping (the value chain), plus marketing &
sales, administration, IT and production technology (OT). External dependencies: **electricity** and a
**logistics provider** that both delivers raw materials/parts (inbound) and ships finished products (outbound).
Raw aluminium and external parts for assembly are also needed.

---

## 2. Single event or 10-year window? (what the professor meant, and what we recommend)

### 2.1 What he said

> *"Work on single event … or you can do it in 10 years, as you prefer. … over 10 years, if you can allow
> 26 million. In the first event, you lose 3 million … you're remaining with 23, then you have another event
> … it's not a single event, like a big earthquake … it's a sum of several small events. … you can see how
> many days in total you can allow for 10 years … I think more, smaller disruptions will have lower impact
> because the contractual penalties will be lower, rather than in one long disruption."*

The game simulates the company over **10 years** against **repeated cyber attacks** (ransomware, DDoS, …;
lecture 18). The case seems to give a **maximum tolerable loss** (the risk appetite) of **26 M€**. The
professor is saying that this 26 M€ can be read in two ways.

### 2.2 The two framings

**A. Single-event framing (the "classic" BIA from lectures 12 and 14)**

- Take **one** disruption of a function and ask how long it can last before its impact becomes unacceptable.
- With money: MTPD = the number of days *d* at which the cumulative loss of **one event** *L(d)* reaches the
  tolerable threshold.
- If the whole 26 M€ is the threshold for a single event, you get a very long MTPD. That is the
  "big earthquake" logic: one catastrophic event uses up the whole appetite.
- *Advantage:* simple, and it is exactly the lecture 14 method (first "High" cell = MTPD).
- *Limit:* it ignores that the game has **many events in 10 years**. If every event were allowed to cost
  26 M€, the company would end up far beyond its appetite.

**B. 10-year window framing (a budget over the whole simulation)**

- The 26 M€ is a **cumulative budget** for 10 years. Every event "spends" part of it:
  26 → 23 after a 3 M€ event → … The plan works if the total loss over 10 years stays ≤ 26 M€.
- Dividing the budget by the daily loss gives **how many days of disruption in total** the company can afford
  in 10 years: `D_total = (26 M€ − one-off costs) / daily loss`.
- Those days can then be **shared out across the expected events**. Their number comes from the threat section
  of the case, so this split belongs to the strategy step, not to the BIA (see §2.4).
- *Advantage:* consistent with the game's objective (the total cost over 10 years) and with a threat profile
  of frequent, medium-sized events.
- *Complication:* losses are **not linear** (see below), so a total of days is not enough on its own.

### 2.3 Why the two framings give different answers: penalties are non-linear

The professor's last remark is the key point. If contractual penalties grow faster than linearly with the
length of a disruption (the buffer stock runs out, the OEM escalates, the contract is lost), then:

```
L(one 10-day event)  >  L(ten 1-day events)        (same total days, different cost)
```

So it is not enough to count total days: **the length of each single event matters**. In the 10-year view,
this gives the main design rule for the game: **keep each event short (a short RTO), even if events still
happen**. In practice that means investing in recovery speed, not only in prevention.

### 2.4 What the professor clarified next: one scenario, any cause

Shortly after, he added (lecture 19, in class):

> *"There is one scenario: you just want to estimate how long a disruption you can afford, and that's it. Just
> what would be the impact of disruption? It doesn't matter if it's DDoS, … an earthquake, or whatever. How
> long can your different functions stop? That's all."*

This settles the question. **The BIA is threat-agnostic** (as lecture 14 already said: *"it doesn't matter what
the cause is … what really matters is the process that cannot be executed"*). For this exercise we do **not**
model ransomware vs DDoS and we do **not** count how many attacks happen. We take **one generic scenario:
function X is unavailable for d days**, and for each function we estimate **how long it can stop** before the
impact becomes unacceptable. Threats, their frequencies and their vulnerabilities belong to the next step
(threat section of the case + strategy, lecture 20). That is where the number of events comes in.

### 2.5 Our recommendation: one generic scenario, read with both lenses

For the BIA, the "single event vs 10 years" choice is only about **which tolerable loss** sets the limit.
We give both answers, because they cost one line each and they are what the strategy needs on Thursday:

1. **Single disruption (main answer = the MTPD):** for each function, the number of days *d* after which one
   disruption becomes unacceptable. It is read from the impact × time matrix (first **H**, §3), and checked in
   money where the case gives numbers: `L_f(d)` against the tolerable loss for one disruption.
2. **10-year window (complementary answer = the "days budget"):** with a tolerable loss of 26 M€ over 10
   years, the **total days of stop** each function can afford over the whole horizon:
   `D_total,f ≈ 26 M€ / daily loss of f` (fewer than that if penalties escalate). This involves no threats
   either: it is the same generic scenario seen as a cumulative budget.

Why we keep both:
- The MTPD (1) is what the BIA method asks for and what sets the **RTO** of the solutions.
- The days budget (2) is what the game is scored on (total cost over 10 years). On Thursday, once we know how
  many events to expect from the case, we can split it: `days per event ≈ D_total / N`. If that is shorter than
  the MTPD, the **budget** sets the RTO, not the MTPD.
- The penalty non-linearity (§2.3) explains why we prefer to **cap the length of each disruption**
  (a short RTO) rather than only reduce how many disruptions happen.

In the report: one paragraph that states the choice (generic, cause-independent scenario; MTPD per single
disruption; 26 M€ read as a 10-year days budget for the strategy) and why. As the professor said, *"put your
logic … it just has to make sense."*

**Simple numerical illustration (HYPOTHETICAL numbers, only to show the arithmetic):** if a full production
stop costs 0.5 M€/day, the 26 M€ budget covers 52 days of total stop in 10 years, about 5 days per year. If
the qualitative MTPD of manufacturing is 3 days and the case later suggests about 10 relevant events in
10 years, the budget allows about 5 days per event: the MTPD (3 d) is stricter and sets the RTO (≤ 2 d). With
20 events the budget would allow only about 2.6 days per event, and it would become the binding limit.

---

## 3. BIA table: impact over time (qualitative, per function)

**Scale (worst case across impact types, as in lectures 12 and 14):**
**L** = low, absorbable (buffer stock, overtime, catch-up);
**M** = significant but tolerable (some lost orders, first penalties, customer complaints);
**H** = unacceptable (penalties escalating or contract at risk, customers lost, the tolerable loss
of one disruption exceeded).
Once the case numbers are in, each threshold can be tied to money: H = loss ≥ the tolerable loss of one
disruption, M = loss ≥ one third of it (calculator, sheet `Inputs`).

**MTPD rule (lecture 14):** MTPD = the first time bucket in which the impact becomes **H**.
**Main driver:** F = financial (lost margin), C = contractual/legal (penalties), O = operational (it stops
other functions), R = reputational.

| # | Business function | 4 h | 1 d | 3 d | 1 wk | 2 wk | 1 mo | Main driver | **MTPD** |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|---|:-:|
| F1 | **Manufacturing** (aluminium parts production) | L | M | **H** | H | H | H | C, O, F: all 4 revenue channels depend on it; contractual penalties once the finished-goods buffer runs out | **3 d** |
| F2 | **Assembly** (own + external parts) | L | M | **H** | H | H | H | C, O: same value chain as F1; nothing ships without it | **3 d** |
| F3 | **Shipping / outbound logistics** (via the logistics provider) | L | M | **H** | H | H | H | C, R: contractual deliveries late → penalties; goods pile up | **3 d** |
| F4 | **Procurement & inbound** (raw aluminium, external parts) | L | L | M | **H** | H | H | O: production stops when the raw-material/parts stock runs out | **1 wk** |
| F5 | **Contractual order management** (50 %: schedules, ERP/EDI) | L | L | M | **H** | H | H | C, O: production keeps running on the known schedule for a few days, then planning stops | **1 wk** |
| F6 | **Phone sales** (25 %) | L | L | M | **H** | H | H | F, R: customers call competitors; fallback on mobile phones / manual order taking | **1 wk** |
| F7 | **Web shop** (25 %) | L | M | **H** | H | H | H | F, R: online orders are lost (not deferred) and the outage is publicly visible | **3 d** |
| F8 | Marketing & sales (campaigns, account management) | L | L | L | L | M | M | R | **> 1 mo** |
| F9 | Administration (accounting, invoicing, payroll, compliance) | L | L | L | M | M | **H** | F, C: payroll and tax deadlines, cash flow from invoicing | **1 mo** |

**Why F1–F3 share the same MTPD.** Manufacturing → assembly → shipping is one value chain. If one link stops,
the whole chain stops. Lecture 14 (professor's comment on the hospital exercise) says the MTPDs of
interconnected activities must be **aligned**. Giving 3 days to manufacturing and 2 weeks to shipping would be
inconsistent.

**Why the web shop (F7) is more urgent than phone sales (F6), even though both are 25 %.** Web customers find
an alternative online immediately, and the outage can be seen from outside (reputational impact). Phone
orders can fall back on mobile phones and manual order taking.

**Why procurement (F4) has a longer MTPD.** Raw material and parts stock acts as a buffer. Its length (days of
stock) is an input to take from the case. If the case says "just-in-time, no stock", F4 drops to 1–3 days.

---

## 4. BIA table: MTPD, RTO, RPO, dependencies, criticality

| # | Function | MTPD | **RTO (proposal)** | Minimum capacity at the RTO | Internal dependencies | External dependencies | **BC criticality** | Recovery priority |
|---|---|:-:|:-:|---|---|---|:-:|:-:|
| F1 | Manufacturing | 3 d | **≤ 2 d** | contractual orders first (50 %) | OT, IT (ERP/MES), F4 | Electricity, raw aluminium | **High** | 1 |
| F2 | Assembly | 3 d | **≤ 2 d** | contractual orders first | F1, OT, IT | External parts supplier | **High** | 1 |
| F3 | Shipping | 3 d | **≤ 2 d** | contractual deliveries | F2, IT (shipping docs) | Logistics provider | **High** | 1 |
| F7 | Web shop | 3 d | **≤ 1 d** | accepting orders (even with delayed delivery) | IT (web/e-commerce, ERP) | Hosting/ISP (if external) | **High** | 1 |
| F4 | Procurement & inbound | 1 wk | **≤ 4 d** | orders for critical materials | IT (ERP) | Logistics provider, suppliers | **Medium-High** | 2 |
| F5 | Contractual orders | 1 wk | **≤ 4 d** | known schedules | IT (ERP/EDI, e-mail) | Customers' systems | **Medium-High** | 2 |
| F6 | Phone sales | 1 wk | **≤ 3 d** | manual order taking | Telephony, IT (ERP) | Telecom provider | **Medium** | 2 |
| F9 | Administration | 1 mo | **≤ 2 wk** | payroll + invoicing | IT (ERP/accounting) | Bank | **Low** | 3 |
| F8 | Marketing & sales | > 1 mo | **≤ 3 wk** | none | IT | (none) | **Low (not in BCP)** | 3 |

**RTO rule:** RTO < MTPD, with a margin to activate the solution and verify it (lecture 12: *"if the process
can be interrupted for one week, the objective may be to have all recovery solutions in place in five
days"*).

**Supporting resources (cyber-relevant).** These are not business functions. Their **RTO is set by the most
demanding function that uses them** (lecture 12: business RTO vs IT RTO):

| Resource | Used by | **Business RTO** | **RPO (proposal)** | Notes for the game |
|---|---|:-:|:-:|---|
| R1 IT: ERP/MES, e-mail, file servers | F1–F7, F9 | **≤ 1 d** (set by F7, then F1–F3) | **≤ 4 h** for orders and production data (≤ 24 h if the case only allows daily backups) | Main ransomware target: backups must be **offline/immutable**, otherwise the RPO does not hold |
| R2 Web/e-commerce platform | F7 | **≤ 1 d** | **≤ 1 h** (online orders) | DDoS target: protection/CDN cuts the downtime, not the frequency |
| R3 OT: PLC/CNC programs, SCADA, production technology | F1, F2 | **≤ 2 d** | last validated configuration (backup on every change) | IT→OT propagation is what turns a cyber attack into a production stop |
| R4 Electricity | F1, F2 (and IT) | hours (limited by F1) | n/a | External dependency, not a cyber one: a generator/UPS covers short outages |
| R5 Logistics provider (inbound **and** outbound) | F3, F4 | **≤ 2 d** | n/a | **Single point of failure**: the same provider covers both flows. An alternate provider or contract is a candidate solution |

**Checking IT RTO against business RTO.** In the game, the "IT RTO" is the recovery time that the BC solutions
actually deliver. If it is longer than the business RTO in the table, either we buy a faster solution or we
**accept the risk** and say so (lecture 12, "do nothing").

---

## 5. Financial impact model (to fill in with the case numbers)

The full calculation is in `BIA_calculator.xlsx`. The logic:

```
R_day        = annual revenue / working days per year
ℓ_lost(d)    = R_day × margin × (s_phone × lost_phone + s_web × lost_web)      [orders lost for good]
ℓ_contract   = R_day × margin × s_contract × lost_contract                     [usually ≈ 0: deferred, not lost]
P(d)         = p1 × min(d, k) + p2 × max(d − k, 0)                             [penalties, escalating after k days]
C_extra(d)   = c_day × d + C_restore                                           [overtime, express shipping, IR, restore]
L(d)         = (ℓ_lost + ℓ_contract) × d + P(d) + C_extra(d)                   [loss of one event lasting d days]
```

- Use the **contribution margin**, not revenue: fixed costs are paid anyway, so counting revenue would
  double-count.
- **Contractual orders** (50 %) are usually **deferred**, not lost. Their impact comes from the
  **penalties**. Phone and web orders (25 % + 25 %) are partly **lost for good**.
- The **penalty escalation after k days** captures the professor's point that several short events cost less
  than one long one.
- The calculator gives: the curve L(d) for d = 1…30 days, the financial MTPD of a single disruption, the
  total days of stop that fit in the 26 M€ 10-year budget, and (optional, for lecture 20) days per event for
  a chosen number of events N.

**Inputs to take from the case PDF** (yellow cells in the workbook): annual revenue, contribution margin,
working days, channel split (50/25/25 already known), contractual penalties (rate and any escalation), share
of phone/web orders lost per day of disruption, finished-goods and raw-material buffers, extra recovery costs,
tolerable loss (26 M€?). The expected number of events (threat section) is **not** a BIA input: it is only
needed for the strategy step.

---

## 6. Explanation for the report (summary paragraph, draft)

> We ran a process-level BIA on the nine business functions of the company. For each function we estimated
> how the impact (financial, contractual, operational, reputational) grows with the length of the disruption
> (4 h to 1 month) and took as MTPD the first interval in which the impact becomes unacceptable. The three
> functions of the value chain (manufacturing, assembly, shipping) and the web shop come out as critical
> (MTPD 3 days, RTO ≤ 1–2 days). Contractual orders, procurement and phone sales are second priority
> (MTPD 1 week). Administration and marketing are not critical for the BCP. Since the simulation covers
> 10 years, we also translated the 26 M€ tolerable loss into a budget of total days of stop per function. The
> analysis is cause-independent: it asks how long each function can stop, whatever the disruption (cyber attack,
> power outage, supplier failure). Threats and their frequency come in at the strategy stage. Penalties grow with the length of a disruption, so our strategy gives priority to **short
> recovery times** for IT/OT and the web platform. Prevention alone is not enough: what matters is how fast the
> company recovers.

---

## 7. Theory sources used (Cyber-Appunti repo)

- Lecture 12 (`TRG/lecture 12/notes/lecture-12.tex`): MTPD, RTO, RPO, impact types and scales, critical
  resources, business RTO vs IT RTO, "do nothing", BIA ↔ RA.
- Lecture 14 (`TRG/lecture 14/material/transcription-14.txt`): the BIA exercise (impact × time matrix, MTPD =
  first H, aligned MTPDs, BIA is independent of the threat).
- Lecture 18 (`TRG/lecture 18/material/transcription-18.txt`): the game introduction, dependencies and
  cascading effects (electricity, logistics).
- Lecture 19 (`../materiale/notes-19_lecture-19.txt`): the case and slide 20.
- Lecture 10 (`TRG/lecture 10/notes/lecture-10.tex`): risk treatment options (insurance = transfer).
