# Minor 2: report blueprint (BC strategy against cyber attacks, serious game)

**Status:** lecture 19 done (BIA); lecture 20 (game) still to come. This is the skeleton of the final report.

## What is asked (lectures 9, 18, 19)

- In groups of up to 3, plan a business continuity strategy for a manufacturing company (aluminium car
  parts, central Italy) against cyber attacks (ransomware, DDoS, …), using the simulation tool developed at
  Politecnico.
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
| 2 | Company context | Products, channels 50/25/25, functions, assets (IT/OT), suppliers and dependencies (electricity, logistics), existing practices (from the case PDF) | **needs the case PDF** |
| 3 | **Business Impact Analysis** | Single event, generic and cause-independent scenario; one column per function plus combinations (OT, IT, electricity); stocks, catch-up, penalties after 2 d / non-delivery after 3 d; MTPD/RTO/RPO; listed assumptions | **draft ready**: `BIA/BIA_slide20.md` + `BIA/BIA_calculator.xlsx` |
| 4 | Threats and exposure | Cyber threats from the case (frequency, vulnerability); link to functions/resources (BIA ↔ RA) | lecture 20 |
| 5 | Strategy design | Options considered → chosen; parameters; why (cost/benefit vs BIA loss); insurance yes/no + deductible/cap; what we accepted ("do nothing") and why | lecture 20 |
| 6 | Simulation results | Total cost broken down (investment, premiums, losses), compared with the baseline (no investment), any iterations and sensitivity analysis | lecture 20 |
| 7 | Discussion and lessons | What worked or didn't, the non-linearity of penalties, limits of the model and of our assumptions | lecture 20 |
| A | Annex | Full BIA tables, calculator (formulas visible), simulation screenshots | partial |

## Strategy reasoning (to bring to Thursday's game)

1. **Baseline first**: simulate with no investment, to get the 10-year loss without a strategy.
2. **Protect the RTO of the critical functions** (assembly, shipping, web shop and the shared OT/IT/electricity resources: MTPD ≈ 3 d, RTO ≤ 1 d; manufacturing is protected by the 3 d parts stock): IT/OT
   solutions that cut the **length** of each disruption (offline/immutable backups, DR, network
   segmentation between IT and OT, DDoS protection for the web shop).
3. **External dependencies**: the logistics provider is a single point of failure (inbound + outbound) →
   consider an alternate provider; electricity → generator/UPS if offered.
4. **Insurance as a complement**: cover the residual tail (long/catastrophic events). Pick a deductible close
   to the per-event loss we already cover with BC solutions.
5. **Marginal check**: keep a solution only if (loss avoided over 10 years) > (cost over 10 years). Record
   what we accept.
6. **Iterate**: change one parameter at a time and record the effect on the total cost (this gives the
   sensitivity analysis for §6).

## Open items / inputs needed

- [ ] **Case PDF and slides** (`TRG_Cyber_BCG cyberattack_2026_sildes.pdf`) → put them in `materiale/`. Needed
      to line the BIA up with slide 20 and to fill in the numbers in the calculator.
- [ ] Check in the PDF: stocks (parts 3 d, raw material 6 d, finished goods?), catch-up capacity (+10-20 %), penalties (after 2 d) and non-delivery (after 3 d), 26 M€.
- [ ] Lecture 20 notes/transcription → `materiale/`.
- [ ] Group's review of the qualitative ratings (L/M/H, MTPD) in the BIA.
- [ ] Group composition (max 3) and the GenAI statement.
