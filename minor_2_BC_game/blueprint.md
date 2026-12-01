# Minor 2: report blueprint (BC strategy against cyber attacks, serious game)

**Status:** lecture 19 done (BIA); lecture 20 (game) still to come. This is the skeleton of the final report.

## What is asked (lectures 9, 18, 19)

- In groups of up to 3, act as the BC Manager of **Carware** (auto parts in cast and machined aluminium, central
  Italy, ≈ 400 M€/year, assemble-to-order) against **ransomware** and **DDoS**, using the BCG simulator
  (case: `materiale/Story_Carware_cyber_2026.pdf`).
- Two parts (lecture 19, slide 21): **(1) the BIA** (slide 20, done in class on 1/12) and **(2) the strategy in the
  simulator** (lecture 20), then the report: *"just explain what and how you did it, and it will be enough to submit
  as the final report"*.
- Choose **BC solutions** (and set their parameters/quantities) and optionally **insurance**. Then simulate
  **10 years** and get the **total cost** (investment + premiums + losses).
- **Deliverable:** a short report that *"summarizes and transparently reports the decisions you made to
  design your plan"* (lecture 9). A PDF, possibly in a ZIP with an Excel file showing the formulas.
- **Deadline:** **22 December 2026**, via WeBeep (minor 2 slot). The instructions PDF says "22 Dec 2025": that
  is a typo, the professor confirmed 2026 in lecture 9.
- Team names on the cover page **and in the file name**. GenAI statement attached (the yellow parts
  filled in).
- Bonus: +0.5 for a good minor, up to +1 for two.
- Note: the instructions PDF lists as minor 2 *"Critical discussion of a critical incident in an
  interdependent networked infrastructure system (Class 19)"*. That is last year's description. This year
  minor 2 is the BC serious game (lectures 9 and 18).

## Report structure (target ~6–10 pages + annex)

| § | Section | Content | Status |
|---|---|---|---|
| 0 | Cover + GenAI statement | Names, course, date; disclosure (annex) | to do |
| 1 | Introduction and objective | Company, game objective (min. total cost over 10 years), approach | draft possible after lecture 20 |
| 2 | Company context | Carware: ATO, 24/7, 50 k€/h; channels 50/25/25; functions (Table 1); assets (Fig. 2); stocks; suppliers and external services (electricity Eldy, logistics LP, maintenance); current practices: cold site for IT/OT | data available (case §2–3, §7) |
| 3 | **Business Impact Analysis** | Slide 20 table in € with the professor's formulas (simulation as a check), MTPD at the 26 M€ threshold, sensitivity on penalties, RTO vs current capability | **done (draft for review)**: `BIA/BIA_part1.md` (+ PDF) + `BIA/BIA_carware_slide20.xlsx` |
| 4 | Threats and exposure | Ransomware 25 %/year (IT+OT 100 %, 3 M€ fine, no decryption), DDoS 40 %/year (IT 60 %, OT 30 %, 12 h); damages and recovery times (case Tables 7–9); external services (RTO/RLO) | data available (case §5–7) |
| 5 | Strategy design | Options considered → chosen; parameters; why (cost/benefit vs BIA loss); insurance yes/no + deductible/cap; what we accepted ("do nothing") and why | lecture 20 |
| 6 | Simulation results | Total cost broken down (investment, premiums, losses), compared with the baseline (no investment), any iterations and sensitivity analysis | lecture 20 |
| 7 | Discussion and lessons | What worked or didn't, the non-linearity of penalties, limits of the model and of our assumptions | lecture 20 |
| A | Annex | Full BIA tables, calculator (formulas visible), simulation screenshots | partial |

## How the game is scored (case §10, slides 21–22)

`TOTAL EXPECTED COST (10 years) = Premium + BCI + NetLoss(DDoS) × prob10y(DDoS) + NetLoss(Ransomware) × prob10y(RW)`

- BCI = implementation cost of the BC solutions. Premium = insurance package (1: 1 M€ … full: 18 M€).
- NetLoss = loss of **one** attack after insurance (physical + fines + revenue loss + BC deployment).
- Baseline example on slide 22 (no solutions, package 5): DDoS 16.8 M€/attack × 4.5 expected attacks,
  ransomware 27.4 M€ × 3.0 → **158.3 M€** total. That is the number to beat.

## Options (case §9, Table 9) and the simulator variables

| # | Solution | RTO / RLO / RPO | Cost | Variable |
|---|---|---|---|---|
| 1 | Finished-goods storage (default 1 h) | – | €3k/100 m² | AFP 0–10 d |
| 2a/b/c | More stock of raw material / internal parts / external parts | – | €1k/2k/2k per 100 m² | ARM/AIP/AEP, DRM/DIP/DEP |
| 3 | Generators | instant, 100 % | €1M + €1k/h | El backup |
| 4a/b | Alternative inbound/outbound shipping (trucks) | 0 d, up to 100 % | up to €10–12k/h | ITRM/ITEP/OTFP 0–30 |
| 5 | IT backup: cold (current) / warm / hot | 48 h·60 % / 12 h·80 % / 2 h·100 %; RPO 24/4/1 h | – / 150k / 300k | IT backup 0–2 |
| 6 | OT backup: cold (current) / warm / hot | 96 h·50 % / 24 h·75 % / 6 h·100 %; RPO 24/4/1 h | – / 350k / 600k | OT backup 0–2 |
| 7 | Ransomware prevention (training + tools) | probability −40 % | 400k | 0–1 |
| 8 | IT/OT segmentation | ransomware does not reach OT | 200k | SEG |
| 9 | Incident response plan + workarounds | 8 h, 40 % | 300k | IRP |
| 10 | DDoS prevention/mitigation | 2 h, 100 % | 400k | DDoS-pm |
| – | Insurance packages 1–5 / full | see case §8 | 0.5–18 M€ | Ins 0–6 |

## Strategy reasoning (to bring to Thursday's game), based on the BIA

1. **The BIA's knee is at about 1–2 days**: before that a disruption costs ≤ 0.5–1 M€, after that non-deliveries
   and penalties grow by millions per day. Aim for **RTO ≤ 1 d for OT/assembly**.
2. **Biggest gap = OT under ransomware** (cold site: 4 d at 50 %, 10 d to 100 %). Candidates: segmentation (200k,
   keeps ransomware out of OT), warm OT (350k, 24 h at 75 %), workarounds (300k, 8 h at 40 %).
3. **Ransomware prevention** (400k, −40 % probability) acts on prob10y, which multiplies a ~27 M€ loss.
4. **Internal-parts stock (AIP/DIP)**: each extra day lengthens the window in which a manufacturing stop only
   costs catch-up. Cheap (€2k/100 m²).
5. **DDoS**: DDoS-pm (400k, 2 h) vs the DDoS loss × 4.5 attacks. IT warm/hot for the web shop (0.3 M€/day).
6. **Insurance**: compare premium against expected payout (the 10 M€ combined cap in full coverage is per
   incident). Packages 4/5 (business recovery) are cheap.
7. **Method**: baseline → one change at a time → record ΔTotal cost (this is the sensitivity analysis for §6).

## Open items / inputs needed

- [x] Case PDF and slides in `materiale/`.
- [ ] Ask the professor by e-mail: penalty on the value of the **late delivery** or of the **60-day order**? (BIA_part1 §6)
- [ ] Lecture 20 notes/transcription → `materiale/`.
- [ ] Group review of the BIA assumptions (A1–A8) and results.
- [ ] Group composition (max 3) and the GenAI statement.
