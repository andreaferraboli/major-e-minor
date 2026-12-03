# HANDOFF: Minor 2, BCM Serious Game (Carware)

**Last updated:** 1 December 2026, after lecture 19. **Next lecture:** lecture 20, Thursday, when the game is
played online. **Deadline for minor submission:** **22 December 2026** on WeBeep (minor 2 slot). The instructions
PDF says 2025, but the professor confirmed 2026 in lecture 9.

This file tells whoever picks up the work (a person or an AI assistant) what has been done, which decisions were
taken and why, and what remains.

---

## 1. The assignment in short

- The group (max 3 people) plays the BC Manager of **Carware**, an auto-parts manufacturer: assemble-to-order,
  24/7, 50 k€/h of orders, 50 % contractual / 25 % phone / 25 % online. The threats are **ransomware** (25 %/year)
  and **DDoS** (40 %/year).
- **Part 1: Business Impact Analysis** (slide 20 / case Table 3). Done in class on 1 December. **✅ completed
  (draft).**
- **Part 2: strategy in the BCG simulator** (lecture 20): choose insurance, BC solutions and parameters, run the
  simulation, and minimise
  `TOTAL EXPECTED COST = Premium + BCI + NetLoss(DDoS)·prob10y(DDoS) + NetLoss(RW)·prob10y(RW)` (case p. 21).
  **⏳ to do.**
- **Report:** *"just explain what and how you did it, and it will be enough to submit as the final report"*
  (lecture 19). Submit a PDF. Team names go on the cover **and in the file name**. Attach the **GenAI disclosure**
  statement (lecture 9). An Excel file with visible formulas can be added in a ZIP.
- Bonus: +0.5 for one good minor, up to +1 for two.

## 2. Folder map

| Path | Content | State |
|---|---|---|
| `materiale/Story_Carware_cyber_2026.pdf` | **the case**: company, dependencies, BIA, threats, vulnerability, practices, insurance, BC solutions, simulation | source |
| `materiale/TRG_Cyber_BCG cyberattack_2026_sildes.pdf` | lecture 19 slides (20 = BIA, 21 = simulator parameters, 22–23 = outputs) | source |
| `materiale/notes-19_lecture-19.txt` | lecture 19 notes, including the professor's clarifications on the BIA | source |
| `materiale/*.annotations.md`, `materiale/18_SLIDES_TRG_Cyber_CIR Introduction_2026.pdf` | the slide PDFs now carry notes (2026 BIA scale, insurance, MTPD); lecture 18 deck added | source + notes |
| `materiale/anno_2025/` | 2025 deck (slide 68 = last year's filled BIA) and 2025 case, for comparison | reference |
| `materiale/corso_BCM/` | course decks, exercises and standards behind the minor (lectures 6-19), map in `materiale/README.md` | source |
| `materiale/trascrizioni/`, `materiale/appunti/TRG_orale.pdf` | extra transcripts and Andrea's course notes (Carware numbers 2026) | source |
| `BIA/BIA_part1.md` + **`BIA/BIA_part1.pdf`** | **complete Part 1** (6 pages): data, method, formulas, assumptions, table in €, interpretation, cross-check, MTPD → RTO | ✅ draft for review |
| `BIA/BIA_carware_slide20.xlsx` | sheet `Prof_method_2026` (**main table**, live formulas) + `BIA_slide20` (simulation) + `BIA_alt_order60` (penalty sensitivity) + `Assumptions` + `Trace_Assembly_2d` | ✅ |
| `BIA/bia_sim.py`, `BIA/make_xlsx.py` | hourly simulation of the case rules, and the Excel generator | ✅ |
| `teoria/teoria_BC_BIA.md` | theory from lectures 10–19 (BIA, MTPD/RTO/RPO, solutions, insurance, dependencies) with paths into the Cyber-Appunti repo | ✅ |
| `blueprint.md` | report structure, list of options and costs, strategy reasoning, checklist | ✅ to be updated after lecture 20 |

Course theory: the `Michele-Arici/Cyber-Appunti` repo, folder `TRG/` (lecture 12 notes, lecture 14 transcript, …).
Note: the Cyber-Appunti sync does **not** include the PDFs, which is why they were copied into `materiale/`.

To regenerate the numbers:

```bash
cd minor_2_BC_game/BIA && python3 bia_sim.py && python3 make_xlsx.py
```

---

## 3. What was done (Part 1, BIA)

### 3.1 Decisions taken, and why

1. **Single event, independent of its cause.** The professor in lecture 19 said *"How long can your different
   functions stop? It doesn't matter if it's DDoS or an earthquake"* and *"maybe it's better to estimate the single
   event impact"*. The 10-year view only comes in through the simulator's formula (Part 2).
2. **26 M€ is the "High" threshold for one event, not a budget.** Case Table 4: Low ≤ 13 M€, Medium ≤ 26 M€,
   High > 26 M€. Last year's solution used 10 M€ the same way. MTPD = the first hour at which the loss of one event
   exceeds 26 M€.
3. **Main table = the professor's method.** Its formulas were reverse-engineered from his solution of last year's
   identical exercise. They reproduce it **exactly** (same data: 50 k€/h, 25 % online, 20/50/80 %, 3 days, +20 %,
   1,000 €/h):
   - non-delivery = 50 k€/h × max(h − 72, 0)
   - penalties = rate(h) × 25 k€/h × h (20 % from 48 h, 50 % from 120 h, 80 % from 240 h)
   - production recovery = 2 × 1,000 €/h × 5 × (0.5h + 0.5·min(h, 72))
   - online = 12.5 k€/h × h; OT = non-delivery + penalties; Full = everything added
4. **This year's change:** manufacturing is shifted by the **3 days of internal-parts stock** (the professor said:
   *"if you have stocks of parts, you can continue assembly … the impact will not start after 1 hour"*).
5. **Cross-check:** an hourly simulation (`bia_sim.py`) with the case rules: contractual priority, cancellation of
   each order after 3 days, penalty on each delivery's own delay. It gives the same MTPD within ±3 %, except Full,
   where the professor's simple sum counts online orders twice.

### 3.2 Results

| Activity | 1 d | 3 d | 7 d | 14 d | 21 d | **MTPD (> 26 M€)** | Required RTO |
|---|--:|--:|--:|--:|--:|:-:|:-:|
| Manufacturing | 0 | 0 | 1.68 | 14.88 | 26.64 | **495 h (20d 15h)** | ≤ 3 d |
| Assembly | 0 | 0.36 | 6.90 | 19.92 | 31.68 | **423 h (17d 15h)** | ≤ 1 d |
| IT system | 0.30 | 0.90 | 2.10 | 4.20 | 6.30 | **2081 h (86d 17h)** | ≤ 2 d |
| OT system | 0 | 0.36 | 6.90 | 19.92 | 31.68 | **423 h (17d 15h)** | ≤ 1 d |
| Full (IT+OT) | 0.54 | 1.98 | 10.20 | 26.16 | 40.86 | **335 h (13d 23h)** | ≤ 1 d |

(M€ per single disruption.) Production recovery alone: 10 k€ per hour lost, 0.24 M€ per day.

**Key messages for Part 2**
- The curve bends sharply **between 1 and 3 days**: penalties start at 2 d, lost orders at 3 d, the 50 % bracket
  at 5 d. After that the loss grows by ≈ 1.5–2 M€ per day. **The RTO must stay under ~1 day for assembly/OT.**
- **Biggest gap: OT under ransomware.** The current cold site gives 96 h at 50 %, and 10 days to full capacity
  (case Table 9).
- The most critical activities are assembly and OT (no buffer). Manufacturing is protected for 3 days by the
  stock. IT matters through the Full scenario.

### 3.3 Repo reorganisation (done the same day)

Root cleaned up: `corso/` (instructions and general transcripts), `major/`, `minor_1_HOF/` (formerly
`minor_HOF/`), `minor_2_BC_game/`. LaTeX build leftovers and `major/tmp/` removed. Map in the root `README.md`.

---

## 4. What remains to be done

### 4.1 Before lecture 20 (Thursday)

- [ ] **The group reads `BIA/BIA_part1.pdf`** and checks the assumptions (§3.5) and the results. Reword it in your
      own words: the course requires the decisions and the text to be the group's.
- [ ] **E-mail the professor (optional but useful):** is the penalty computed on the late delivery, or on the whole
      60-day contractual order? With the second reading the MTPD falls to ≈ 9–11.5 days (sheet `BIA_alt_order60`).
- [ ] Form the group (max 3) and get the simulator credentials in class.
- [ ] Bring the candidate strategy below (§4.2), so that the 1.5 h in class go on simulating, not reading.

### 4.2 During the game: suggested method

1. **Baseline:** simulate with no solutions and no insurance → record the total cost. Slide 22 shows an example:
   ≈ 158 M€ with package 5.
2. Add **one change at a time** and record ΔTotal cost in a table (it becomes the sensitivity analysis in the
   report). Candidates, in order of expected value for the BIA:
   - **SEG** (segmentation, 200 k€): ransomware does not reach OT. That removes the biggest gap.
   - **Ransomware prevention** (400 k€): −40 % probability on a loss of ~27 M€ × ~3 events.
   - **OT backup** warm (350 k€, 24 h at 75 %) / hot (600 k€, 6 h at 100 %): brings the OT RTO under the knee.
   - **IRP / workarounds** (300 k€, 8 h at 40 %).
   - **IT backup** warm (150 k€) / hot (300 k€); **DDoS-pm** (400 k€, 2 h): for DDoS × 4.5 events.
   - **More internal-parts stock** (AIP/DIP, €2k/100 m²): extends the manufacturing buffer beyond 3 days.
   - **Insurance:** compare premium vs expected payout (packages 4/5 are cheap; full = 18 M€).
   - **Generators / alternative transport:** only if the simulator shows losses from electricity or logistics.
3. Keep the best combination and justify **why** each solution is in, or out ("do nothing" is allowed if it is
   justified, lecture 12).
4. **Record everything:** screenshots of parameters (slide 21) and of results (slides 22–23) for each run.

### 4.3 After the game: the report

Structure (details in `blueprint.md`):
0. Cover with names + GenAI statement
1. Introduction
2. Carware context
3. **BIA** ← reuse `BIA_part1` (shorten if needed)
4. Threats and vulnerability
5. Strategy (options considered/chosen, parameters, reasoning, insurance)
6. Simulation results (baseline vs strategy, table of runs, total cost breakdown)
7. Discussion and lessons learned
8. Annex: Excel and screenshots

- [ ] Add the lecture 20 notes/transcript to `materiale/` (sync from Cyber-Appunti, or paste them).
- [ ] Write Part 2 in `minor_2_BC_game/strategia/` (to be created) with the table of runs.
- [ ] Put it together in a final PDF, with team names in the file name. Optional ZIP with the Excel file.
- [ ] Fill in the **GenAI disclosure** truthfully (tools used, what for, how the outputs were used; lecture 9) and
      have the group check it before submitting.
- [ ] Upload to WeBeep by **22/12/2026**.

---

## 5. Notes for whoever continues

- Data and rules are all in the case PDF. The page numbers are cited in `BIA_part1.md` §2.
- The professor allows simplifications as long as they are **stated and justified** (lecture 19: *"Just explain:
  okay, we consider this, this, and this. It has to make sense."*).
- In class the professor said "6 days of raw material", but the PDF gives **5 days** current level (10 days of
  capacity). That does not affect the BIA, because suppliers and logistics are not disrupted there.
- Do not mix up our BIA losses (loss of income only) with the simulator's per-attack losses, which add fines
  (3 M€ ransomware), physical damage, partial RLO, data loss and external services. This is why slide 22 shows
  16.8 M€ (DDoS) and 27.4 M€ (RW) per attack.
- Work branch: `claude/inspiring-pasteur-repdlq`. Everything is also on `main`.
