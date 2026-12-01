# Theory for Minor 2: business continuity, BIA and strategy

A summary of the course lectures that the minor needs. Paths point to the **Cyber-Appunti** repo
(`Michele-Arici/Cyber-Appunti`, folder `TRG/`).

| Lecture | Content useful for the minor | File |
|---|---|---|
| 10 | IT risk management; risk treatment options (avoid / mitigate / **transfer = insurance** / accept); ransomware risk assessment | `lecture 10/notes/lecture-10.tex` |
| 11 | Business continuity "in a nutshell" (UniCredit): definitions, the *acceptable pre-defined level*, critical resources, testing; BC is "the ambulance, not the hospital" | `lecture 11/notes/lecture-11.tex` |
| **12** | **BCMS, BIA, MTPD/RTO/RPO, impact types and scales, critical resources, solutions design, "do nothing", BIA ↔ RA, BC vs DR** | `lecture 12/notes/lecture-12.tex` |
| 13 | CERTFin tabletop exercise (cyber incident in a hospital, NIS2, provider) | `lecture 13/material/transcription-13.txt` |
| **14** | **Hands-on BIA exercise (PoliMedical): impact × time matrix, MTPD = first "High", aligned MTPDs, critical resources, a BIA independent of the threat** | `lecture 14/material/transcription-14.txt` |
| 18 | Critical infrastructure: dependencies (physical, cyber, geographic, logical), cascading effects, IIM model; **game introduction** | `lecture 18/material/transcription-18.txt` |
| **19** | **Game case presentation + BIA exercise (slide 20)** | `lecture 19/material/notes-19.txt` (copy in `../materiale/`) |
| 20 | Game played online + discussion (Thursday) | (to be added) |

---

## 1. Definitions (ISO 22301 / BCI GPG, lecture 12)

- **BIA**: *"process of analysing the impact over time of a disruption on the organization"*. It is done in
  the **preparedness** phase, to know in advance what to restore first.
- **MTPD** (Maximum Tolerable Period of Disruption): *"the time frame within which the impacts of not resuming
  activities would become unacceptable"*. It is asked of the process owner: *"how long can you survive
  without doing these activities?"*
- **RTO** (Recovery Time Objective): *"the time frame within the MTPD for resuming disrupted activities at a
  specified minimum acceptable capacity"*. **RTO < MTPD always.**
- **RPO** (Recovery Point Objective): the maximum amount of data that can be lost. It sets how often backups
  are taken (RPO 4 h → backup every 4 h).
- **Business RTO vs IT RTO**: the business says how fast it needs an application back; IT says how fast it
  can actually restore it. The IT RTO must be ≤ the business RTO. If it is not, either you invest or you
  **knowingly accept the risk**.
- **Minimum acceptable capacity**: you never recover 100 % straight away. You agree on the minimum level
  needed to keep going.

## 2. BIA method (lectures 12 and 14)

1. **Scope**: products/services → processes → activities. Levels: strategic, tactical, operational.
2. **Impact types**: financial, operational, legal/regulatory/**contractual** (penalties), safety,
   reputational. Choose the ones that matter for the sector.
3. **Impact × time matrix**: for each activity, rate the impact (L/M/H or 1–5) for disruptions of 4 h,
   1 d, 3 d, 1 week, …. The overall value per cell is the **worst** across impact types (worst-case
   principle).
4. **MTPD** = the first time interval in which the impact becomes **High**.
5. **Peak periods, interdependencies** (with other departments/activities), **BC criticality** (L/M/H) → is
   the activity in the BCP or not? A non-critical activity is still important, but it is **recovered
   later**: the BIA also gives the **recovery order**.
6. **Critical resources** (only for critical activities): people, buildings, IT/data (RTO, RPO), suppliers,
   equipment. Name them specifically (which applications, which suppliers), not just the category.
7. **Validation** by top management.

Two points the professors stressed in lecture 14:
- *"The approach is independent from the type of threat … what really matters is the process that cannot be
  executed and the resources that are unavailable."* The threats come in with the **risk assessment**, which
  is then **linked** to the solutions. Confirmed in lecture 19: *"It doesn't matter if it's DDoS … or an
  earthquake … How long can your different functions stop?"*
- Interconnected activities must have **consistent MTPDs**.

## 3. From BIA to strategy (lecture 12, solutions design)

- For each critical resource: a **backup/alternative**, how fast it must be in place, the steps to implement
  it, and its **risks and costs**.
- Strategies by resource type: people (cross-training, back-up team), buildings (alternate site), IT/data
  (backup, DR, cloud), suppliers (**dual sourcing**, stock, contracts), equipment (spares, alternate
  equipment).
- **Cost/benefit trade-off.** "Do nothing / accept the risk" is legitimate when the solution costs too much or
  cannot work within the MTPD, but **the reason must be recorded**.
- **BIA ↔ RA link**: check that the solutions cover the highest risks (e.g. does the backup survive a
  ransomware attack that also encrypts the backups?).
- **BC ≠ DR**: DR is about IT systems and data; BC covers the whole company (people, suppliers, sites, …).

## 4. Risk transfer and insurance (lectures 6 and 10)

- Insurance **does not reduce** likelihood or impact. It **transfers** the financial consequences.
  It does not cover reputational damage or lost customers.
- In the game, insurance (premium, deductible, cap) is **combined with** BC solutions: it covers the residual
  loss that is too costly to cut with BC solutions. Check deductible vs the expected loss per event and the
  cap vs the worst-case event.

## 5. Dependencies and cascading effects (lecture 18)

- Classification of dependencies: **physical** (energy, materials), **cyber** (information), **geographic**
  (the same place), **logical**.
- In the case: **electricity** (physical) and the **logistics provider** (physical, inbound + outbound) are
  external dependencies. **IT → OT** is an internal cyber dependency: an IT attack stops production.
- Cascading effects are worse for **intentional** disruptions (cyber attacks aim for maximum impact) and
  are lessened by redundancy, preparation and coordination.

## 6. Objective of the game (lectures 9, 18, 19)

- Minimise the **total cost over 10 years** = BC investment + insurance premiums + losses from disruptions
  (net of insurance payouts).
- The logic: *"if you invest more, you should lose less, but more than you invested"*. In other words, an
  investment is only worth it if the loss it avoids is larger than its cost.
- *"The result is not so important as the process"*: what gets marked is the **reasoning**, the process and
  the justification of the choices.
