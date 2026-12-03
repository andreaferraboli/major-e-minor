# My annotations on 18_SLIDES_TRG_Cyber_BCG cyberattack_2026.pdf

Highlights and comments I made on the slides of 18_SLIDES_TRG_Cyber_BCG cyberattack_2026.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 2

- Highlighted (yellow): "In this simulation game you will be a Business Continuity Manager of an auto- parts manufacturing company “Carware” located in Italy In this simulation game you will be a Business Continuit parts manufacturing company “Carware” located in Italy"
  My comment: BCG = Business Continuity Game, it is MINOR 2 (lecture 19). the full text is the reading 'BCG_Carware story_cyber_2026'
- Highlighted (green): "You will face a series of choices and make decisions to define the key BCP strategies and parameters for Carware BCP to face cyber-threats You will face a series of choices and make decisions to define the strategies and parameters for Carware BCP to face cyber-threats"

## Slide 3

- Comment pinned at the top right: How to read the triangle
  
  1. Top: Carware, the auto-parts manufacturer (produttore di componenti auto).
  2. Bottom left: Eldy, the electricity distributor, gives power to Carware and to the logistics provider.
  3. Bottom right: LP, the logistics provider, brings materials to Eldy and logistics services to Carware.
  
  So: the three depend on each other, an attack on one hits the other two (interdependency, CIR slides, slide 22).

## Slide 4

- Comment pinned at the top right: The flow of the game
  1. company description;
  2. suppliers and external dependencies;
  3. resilience practices already in place;
  4. BIA (financial impact, critical functions, MTPD and RTO);
  5. threats;
  6. vulnerabilities;
  7. insurance options;
  8. possible BC solutions;
  9. BC strategy (insurance, solutions, parameters), then simulation.
  The orange boxes are the tasks of the players: BIA and strategy.
  So: it is the BIA -> solutions design sequence of the BCM modules.

## Slide 5

- Highlighted (yellow): "ders A half (1/2) of the orders are contractual The customers call in orders regularly w"
  My comment: 1/2 contracts: if late they pay penalties (penali) (slide 11)
- Highlighted (green): "A half (1/2) of the orders are contractual The customers call in orders regularly which makes a quarter (1/4) of total sales Carware also runs a website and Web sales are equal to a quarter (1/4) of total"
  My comment: 1/4 offline
- Highlighted (pink): "ularly which makes a quarter (1/4) of total sal Web sales are equal to a quarter (1/4) of total Carw sales"
  My comment: 1/4 online: if the website is down they are lost and never come back

## Slide 6

- Highlighted (green): "• External parts NOT IMPACTED IN THE SCENARIO"
  My comment: the two suppliers of raw materials and external parts keep working
- Highlighted (yellow): "External services – IMPACTED IN THE SAME SCENARIO • Electricity supply – needed for each of the main busin"
  My comment: energy, maintenance, inbound and outbound logistics: hit by the same attack too

## Slide 7

- Comment pinned at the top right: How to read the dependencies (green = external supply)
  
  1. Raw materials -> raw material stock -> manufacturing.
  2. External parts -> parts storage -> assembly.
  3. Maintenance -> manufacturing.
  4. Electricity -> all the functions.
  5. Logistics: unloading of raw materials and parts, loading and shipping of finished products.
  
  So: electricity and logistics touch everything, that is why their RTO matters so much (slide 14).

## Slide 8

- Highlighted (yellow): "Assemble-to-order (ATO) manufacturing strategy: products are assembled quickly and are customiza"
  My comment: you assemble only after the order, starting from parts in stock: that is why stocks matter (solutions 2a-2c of slide 19)
- Highlighted (yellow): "we consider a continuous operation of the company (24/7)"
  My comment: 24/7: every hour of downtime is lost, there is no night to catch up

## Slide 9

- Comment pinned at the top right: How to read the map of Carware
  
  1. Main facility: offices (billing and order acquisition with the customers) and manufacturing equipment.
  2. Warehouse: parts storage and raw material stock.
  3. Logistics center: assembly equipment.
  4. Top right: IT infrastructure linked to OT infrastructure, and the OT drives both manufacturing and assembly (orange lines).
  
  So: a ransomware that reaches the OT stops production and assembly together.

## Slide 10

- Highlighted (yellow): "evenues are flat hourly equally distributed ove revenue of €50k/hour."
  My comment: the base number of all the calculations: 50,000 euro/hour. 400 million / 50,000 = 8,000 hours, about 333 working days of 24 hours
- Highlighted (green): "Irrecoverable losses from business disruption of lower level performance"
- Highlighted (pink): "BCP setup costs"
- Highlighted (blue): "BCP deployment costs"
  My comment: setup = one-off (una tantum) implementation cost, deployment = cost when the solution is activated

## Slide 11

- Highlighted (yellow): "A quarter of the sales is made online (website) and these cannot be recovered for the periods in which the website is down A quarter of the sales is made online ( periods in which the website is down"
  My comment: online = 12,500 euro/hour lost forever (1/4 of 50,000)
- Highlighted (green): "Over 2 days (20% of the order value) Over 5 days (50% of the order value)"
  My comment: penalties on contracts: over 2 days 20%, over 5 days 50%, over 10 days 80%
- Highlighted (pink): "days (80% of the order value) Online and offline orders are cancelled if not shipped within 3 days, y (becomes equal to missed sales) Non-delivery – O with no penalty"
  My comment: after 3 days an order not shipped becomes a lost sale

## Slide 12

- Highlighted (yellow): "Ransomware:"
  My comment: hits IT (ERP, CRM) and OT (SCADA, PLC), encrypts (cifra) the data: 25% probability in one year
- Highlighted (green): "DDoS Attacks:"
  My comment: blocks the service but does not destroy data: 40% in one year

## Slide 13

- Comment pinned at the top right: Disruption table: ransomware stops IT and OT at 100%, DDoS stops IT at 60% and OT at 30%.
  Physical damage is small compared with the value of the plants (e.g. manufacturing equipment worth 2 M, 15,000 euro of ransomware damage).
  So: the real cost is the interruption, not the hardware.
- Highlighted (green): "DDoS does not cause data loss"
- Highlighted (yellow): "Decryption tools to recover the data from Ransomware are unavailable Decryption tools to recover the dat from Ransomware are unavailable"
  My comment: encrypted data come back only from backups: that is why the RPO matters

## Slide 14

- Highlighted (yellow): "MTPD [days]"
  My comment: Maximum Tolerable Period of Disruption, here in days: 10 for all external services. RLO = Recovery Level Objective, the service level (in %) reached at the RTO. e.g. electricity: with ransomware back to 100% after 48 h, with DDoS back to 50% after 4 h. maintenance 72 h and logistics 120 h with ransomware

## Slide 15

- Highlighted (yellow): "Hot Site (Real-Time Replication): A fully operational, off-site facility with real-time data replication. Hot Site (Re replication."
  My comment: Hot vs warm vs cold site, with the Carware numbers (slide 19, IT)
  
  - cold (the one Carware already has, in bold in the table): daily backup, nothing ready: RTO 48 h, RLO 60% (100% after 5 days), RPO 24 h, so you lose one day of orders;
  - warm: preconfigured systems, copies several times a day: RTO 12 h, RLO 80%, RPO 4 h, 150,000 euro;
  - hot: real-time copy: RTO 2 h, RLO 100%, RPO 1 h, 300,000 euro.
  For OT: cold 96 h and 50%, warm 24 h and 75% at 350,000 euro, hot 6 h and 100% at 600,000 euro.
  
  Trade-off: much shorter times, costs that double. You choose by comparing with the MTPD: online IT alone reaches the High level (> 26 M with the 2026 scale) only after 26,000,000 / 12,500 = 2,080 h (about 87 days, slide 20), so a hot site for IT is probably wasted; for OT, tied to production (full disruption MTPD about 14 days with the 2026 scale, it was about 7 days with the 2025 one), it is a different story.
  The BCG text adds: without updated backups, manual recovery of orders takes 3 x RPO and costs 300 euro/hour of staff (BCG Carware story, p. 14).
- Highlighted (green): "Warm Site (Near-Real-Time Replication): A partially operational site with data replicated at regular intervals (e.g., several times per day). Systems are pre-configured but require activat Warm Site (Near-Real-Time Replication): A pa regular intervals (e.g., several times per day)."
- Highlighted (pink): "Cold Site (Periodic Backups): A backup facility with no active replication. periodically (daily). Time is needed to restore data and reconfigure system"

## Slide 16

- Highlighted (yellow): "Manufacturing and Assembly can be increased by 20% above their nominal value (to clear the production backlog) Manufacturing and A production backlog)"
  My comment: after the disruption you catch up working at 120%, with an extra 1,000 euro/hour for manufacturing and 1,000 for assembly: it is the 'production recovery' row of the BIA. backlog = arretrato

## Slide 17

- Highlighted (yellow): "PRICE"
  My comment: 10-year premium (premio), 2026 prices = 2025 prices x 100 (2025: 10K, 100K, 60K, 15K, 5K, 150K). from the ticks: P1 physical, P2 physical + fines, P3 physical + loss of income, P4 physical + business recovery, P5 business recovery only, full = all four. now the premium is a real cost, to compare with the losses it saves (example on slide 18)
- Highlighted (yellow): "Loss of business income: loss of profit caused by business interruption"
  My comment: the coverage that weighs most in the results (slide 22: loss of business income 13.7 M per DDoS attack, 24.3 M per ransomware attack). in 2026 the prices are 100 times the 2025 ones (package 3 = 6 M for 10 years, full insurance 18 M) and loss of profit is covered only up to 8 M per incident (slide 18)
- Highlighted (green): "Business recovery: expenses incurred for business recovery"

## Slide 18

- Highlighted (yellow): "Individual coverage (for a single incident)"
  My comment: one limit (massimale) for each item and for each single attack: if one attack makes 13.7 M of lost income, the insurer pays at most 8 M, the rest stays with Carware
- Highlighted (pink): "€8M"
  My comment: How do the 2026 limits work? An example with the losses of slide 22
  
  Losses for one attack in the example run of slide 22 (no BC solution):
  - DDoS: physical 0.009 + fines 3.0 + loss of income 13.692 + business recovery 0.084 M;
  - ransomware: 0.09 + 3.0 + 24.329 + 0.12 M.
  Expected attacks in 10 years: 4.5 DDoS and 3.0 ransomware.
  
  1. Package 3 (physical + loss of income, 6 M): loss of income is paid only up to 8 M per attack. DDoS: Carware still pays 13.692 - 8 = 5.692 + fines 3.0 + recovery 0.084 = 8.776 M. Ransomware: 24.329 - 8 = 16.329 + 3.0 + 0.12 = 19.449 M. 10 years: 6 + 4.5 x 8.776 + 3.0 x 19.449 = about 103.8 M.
  2. Full insurance (18 M): physical + fines + loss of income share 10 M. DDoS: 0.009 + 3.0 + 13.692 = 16.701, Carware pays 6.701 M; recovery 0.084 is under the 3 M limit, so the insurer pays it. Ransomware: 27.419 - 10 = 17.419 M; recovery 0.12 under 6 M. 10 years: 18 + 4.5 x 6.701 + 3.0 x 17.419 = about 100.4 M.
  3. The run of slide 22: 158.3 M.
  
  So: with big losses of income the insurance pays back more than the premium, but the limits (8 M, 10 M) are far below the ransomware loss, so a big part stays uncovered: you still need BC solutions that cut the downtime. With good solutions the losses go down and a cheaper package may be enough: compare in the game.
  
  Watch out: the 2026 story (p. 16) still lists the 2025 limits (full 20 M, business recovery 8 M RW and 4 M DDoS, loss of profit 15 M). The slide is the 2026 version: check which limits the game uses.
- Highlighted (green): "Combined single limit"
  My comment: full coverage: physical damage + fines + loss of profit share ONE limit of 10 M per attack. business recovery is apart: 3 M for DDoS, 6 M for ransomware (RW)

## Slide 19

- Highlighted (blue): "3. Backup Electricity (generators)"
  My comment: 1 M setup + 1,000 euro/hour when it runs: covers the 48 h without electricity of the ransomware scenario (slide 14). watch out: the 2026 story (p. 17) says the generators cost 10 M, the slide says 1 M: check in the game
- Highlighted (yellow): "Up to €12K hourly"
  My comment: changed in 2026: up to 12K per hour (the 2025 slide said 10K), the table in the 2026 story (p. 19) still says 10K: check in the game
- Highlighted (pink): "7. Ransomware prevention"
  My comment: prevention too (lowers the likelihood), not recovery
- Highlighted (green): "8. Segmentation (OT separated)"
  My comment: it does not lower RTO or RPO: it is prevention, it lowers the chance that the attack moves from IT to OT
- Highlighted (yellow): "9. Develop and test incident response plans (and workarounds for Manuf. and Assembly)"
  My comment: workaround (soluzione di ripiego): production at 40% within 8 h even with IT/OT down (RLO 40%), 300,000 euro

## Slide 20

- Comment pinned at the top right: How to read the 2026 BIA (and what changed from 2025)
  
  1. Top: the severity scale. The thresholds moved from 2 M / 10 M (2025) to 13 M / 26 M.
  2. Rows: for manufacturing and for assembly, non-delivery, contractual penalties, production recovery and a TOTAL (production recovery and TOTAL are new); IT system: online sales; OT system: manufacturing & assembly; last row: full disruption (IT+OT).
  3. Columns: length of the disruption, from 1 h to 14 days (in 2025 the last column was 15 days; the 2026 story table still says 15).
  4. Last column MTPD: in 2026 it is empty, you compute it. In 2025 the slides gave 160 h for manufacturing/assembly/OT and 800 h for IT, and a second slide with all the numbers gave 227 h and about 7 days for the full disruption; those values used the 2025 thresholds and are no longer valid.
  
  Why it matters: the MTPD is the upper bound (limite massimo) for the RTOs you choose on slide 19 and set on slide 21. With MTPD about 14 days for the full disruption, an RTO of a few days already leaves a good margin; the money question becomes how much loss you accept before that point.
- Highlighted (yellow): "High Economic loss > € 26M"
  My comment: new 2026 scale: Low up to 13 M, Medium 13-26 M, High over 26 M (2025: 2 M and 10 M). same Carware numbers as 2025, so you reach the thresholds (soglie) much later: full disruption MTPD goes from about 7 days to about 14 days
- Highlighted (green): "MTPD"
  My comment: How do you fill the 2026 BIA and find the MTPD?
  
  Story numbers (same as 2025): revenue 50,000 euro/h; 1/2 contractual orders = 25,000 euro/h; 1/4 online = 12,500 euro/h.
  - Online sales (IT): 12,500 euro/h, lost forever. 14 days = 336 h x 12,500 = 4.2 M.
  - Contractual penalties: on the contractual orders of the whole period, 20% from 2 days, 50% from 5 days, 80% from 10 days. 7 days: 50% x 168 h x 25,000 = 2.1 M. 14 days: 80% x 336 x 25,000 = 6.72 M.
  - Non-delivery: after 3 days the orders are cancelled: 50,000 euro/h x (hours - 72). 7 days: 96 h x 50,000 = 4.8 M. 14 days: 264 x 50,000 = 13.2 M.
  - Production recovery: see the note on that row.
  (This method reproduces the filled 2025 BIA, the slide with the numbers that is gone in 2026.)
  
  Full disruption (IT+OT) = online + recovery of both functions + non-delivery + penalties, each counted once:
  1h 22,500; 3h 67,500; 6h 135,000; 12h 270,000; 1 day 540,000; 2 days 1.32 M; 3 days 1.98 M; 5 days 6.36 M; 7 days 10.2 M; 14 days 26.16 M.
  
  MTPD = the moment the row enters High. Between 10 and 14 days the row grows as 87,500 x h - 3.24 M, so it reaches 26 M at h = 29.24 M / 87,500 = about 334 h (13 days 22 h). It enters Medium at about 203 h (8 days 11 h). With the 2025 scale (10 M) the MTPD was about 7 days: same losses, higher threshold.
  
  The other rows stay under 26 M inside the table: IT online 4.2 M at 14 days (High only after 26 M / 12,500 = 2,080 h, about 87 days); OT (non-delivery + penalties) 19.92 M; manufacturing TOTAL about 20.9 M. So their MTPD is beyond 14 days (OT: 70,000 x h - 3.6 M = 26 M at about 423 h, 17 days 15 h). They enter Medium at day 10, when the penalty jumps to 80%.
  
  The curve is drawn on slide 21.
- Highlighted (green): "Production recovery"
  My comment: new row in 2026, with a TOTAL row under it. for each function: catching up at +20% costs 1,000 euro/h, and 1 hour lost needs 5 hours at +20%, so 5,000 euro for each hour of stop (2,500 after day 3, when only the contractual half is still to recover). TOTAL = non-delivery + penalties + production recovery

## Slide 21

- Comment pinned at the top right: How to read the settings screen
  
  Each row is one decision of the BC strategy, with its range:
  - AFP, ARM, AIP, AEP: extra stocks in units of 100 m2 (solutions 1 and 2a-2c of slide 19); DRM, DIP, DEP: the default stock levels;
  - Electricity backup: generators yes/no (solution 3);
  - OTFP, ITRM, ITEP: number of extra trucks, 0-30 (alternative shipping, 4a-4b);
  - IT and OT backup: 0 = none beyond what Carware has, 1 = warm site, 2 = hot site (5a-5b, 6a-6b);
  - ransomware prevention, segmentation, workarounds, DDoS prevention: yes/no (7-10);
  - Insurance: package number 0-6 (6 = full insurance, slide 17).
  
  Watch out: this screenshot is from 2025. The 'Total cost: 10,000' with insurance package 1 is the 2025 price; in 2026 package 1 costs 1 M (slide 17).
  The chart pasted over the screen is the 2026 BIA curve: keep your RTOs well below the MTPD of about 14 days.
- Comment on an area at the centre: the full disruption row of the Carware BIA redone for 2026 as a curve (2026 BIA on slide 20): with the new scale the curve enters Medium (> 13 M) after about 203 h (8 d 11 h) and passes the High threshold (soglia) of 26 M after about 334 h (13 d 22 h): that is the MTPD, about 14 days (with the 2025 scale, 10 M, it was about 7 days). it is the reference to choose the RTOs when you set the strategy: the RTOs must stay well below it, with a margin

## Slide 22

- Comment pinned at the top right: How do you read the results (example run)?
  
  Row 1: expected number of attacks in 10 years (DDoS 4.5, ransomware 3.0). Watch out: with the yearly probabilities of slide 12 (40% and 25%) you would get 4 and 2.5. The values of this run are different, probably they depend on the parameters chosen: ask or check in the game.
  Row 2: net loss for each attack after insurance (DDoS 16.776 M, RW 27.449 M).
  Total 10 years = 4.5 x 16.776 + 3.0 x 27.449 + BCI costs (0) + premium (0.5) = 75.49 + 82.35 + 0.5 = about 158.34 M, the same as the 158.339 in the table.
  Below: gross and net loss for each item: loss of business income dominates (13.7 and 24.3 M).
  
  So: in this run there is no BC solution (BCI implementation cost = 0): it is the base case to improve.
  
  Watch out (2026): this screenshot is the same one as in the 2025 slides. The premium of 0.5 M does not fit the 2026 prices: package 5 costs 0.5 M but covers only business recovery, and here business recovery is not reimbursed (gross = net). With the 2026 prices (slide 17) and limits (slide 18) your own run will give different numbers.

## Slide 23

- Comment pinned at the top right: Detail of the physical damage (click for detail): small amounts, 0.009 M for DDoS and 0.09 M for ransomware.
  So: in Carware the problem is the interruption of the business, not the damage to the plants.
