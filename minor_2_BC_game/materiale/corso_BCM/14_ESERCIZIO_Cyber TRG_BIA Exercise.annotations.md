# My annotations on 14_ESERCIZIO_Cyber TRG_BIA Exercise.pdf

Highlights and comments I made on the slides of 14_ESERCIZIO_Cyber TRG_BIA Exercise.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 2

- Highlighted (yellow): "The BIA is the “process of analysing the impact over time of a disruption on the organization” The aim of the BIA is to:"
  My comment: BIA (Business Impact Analysis) = how much an interruption hurts, and how fast. the key words are 'over time': it does not ask IF it happens, it asks what happens after 1 hour, 1 day, 3 days. ISO 22301:2019 cl. 8.2.2
- Highlighted (green): "Define the timeframes for the Maximum Tolerable Period of Define the timeframes for the Maximum Tolerable Period of Disruption (MTPD), the Recove Maximum Tolerable Period of Disruption (MTPD), the Recovery Time Objective (RTO) for the critical activities Disruption (MTPD), the Recovery Time Objective (RTO) for the critical activities and the Recovery Point Objective Objective (RTO) for the critical act and the Recovery Point Objective (RPO) for data and information and the Recovery Point Objectiv (RPO) for data and information"
  My comment: MTPD and RTO are times for the activities, the RPO is for the data
- Highlighted (pink): "Identify internal and external dependencies Identify intern dependencies"

## Slide 3

- Comment pinned at the top right: How to read the MTPD curve
  
  x = time from the start of the disruption, y = impact on the organisation.
  1. At the start the impact grows slowly, then it speeds up (the S-curve) and gets close to irreparable damage.
  2. The MTPD is the point where the impact becomes 'unacceptably large': from there the organisation cannot bear it any more.
  3. The RTO goes before it, with a margin.
  
  Real numbers in the Carware case (CIPR lecture, slide 68): MTPD about 7 days, when losses pass 10 M.

## Slide 4

- Highlighted (yellow): "Is the activity critical?"
  My comment: yes -> you map its critical resources; no -> the activity goes out of the perimeter of the BCP
- Highlighted (green): "Identification of the main risks."
  My comment: the RA (Risk Assessment) runs in parallel with the BIA: the BIA says how much it hurts, the RA how likely it is and from what

## Slide 5

- Highlighted (yellow): "RPO"
  My comment: Recovery Point Objective: how much data I can afford to lose, e.g. last backup 5 hours before
- Highlighted (yellow): "RTO"
  My comment: Recovery Time Objective: by when I must restart, at least at the minimum acceptable level

## Slide 6

- Highlighted (yellow): "Identification of the critical processes/activities"
  My comment: step 1: what the emergency room (pronto soccorso) does (slide 9)
- Highlighted (green): "BIA execution"
  My comment: step 2: impacts for each time slot -> MTPD (excel sheet, slide 11)
- Highlighted (pink): "Identification of Critical Resources"
  My comment: step 3: people, IT, equipment, suppliers (slide 12), then the solutions

## Slide 7

- Highlighted (yellow): "The PoliMedical is a public hospital founded in 1960 in Milan with 800 beds and 2400 employees"
  My comment: same hospital as the module 4 simulation (attack on the booking system)
- Highlighted (green): "ep. Emergenc Urgency Area Emergency Department ep. Emergenc Urgency Area Emergency Department"
  My comment: the exercise looks only at this box of the chart

## Slide 8

- Highlighted (yellow): "➢Early stabilization of clinical conditions;"
  My comment: stabilization (stabilizzazione): keep the patient alive and stable before anything else
- Highlighted (green): "➢Identification of the pathological event, of transferring the patient to a specific d"
  My comment: find out what the patient has, then send them to the right department

## Slide 9

- Highlighted (green): "Medical xaminatio Medical examination"
- Highlighted (blue): "Hospitalisation or discharge Hospitalisation or discharge"
  My comment: depends on the free beds (posti letto) of the other departments
- Highlighted (pink): "Results"
  My comment: depends on the laboratory: internal dependency on another department
- Highlighted (yellow): "Triage: and gat"
  My comment: registration + colour code: if it stops, nobody knows who is most serious. usually the activity with the shortest MTPD

## Slide 10

- Highlighted (green): "Operations Impact"
- Highlighted (yellow): "Patient Safety Impact ient Saf Impact"
  My comment: How do you use the levels?
  
  For each activity and each time slot you give H, M or L to each of the five types of impact, with these definitions fixed by top management.
  
  In a hospital the patient safety impact almost always decides the MTPD: as soon as it becomes High (severe risk for life) the disruption is intolerable, even if the financial damage is low.
  
  So: you don't take the average of the impacts, the worst one decides.
- Highlighted (pink): "Legal and Regulatory Impact and Regu Impact"
- Highlighted (blue): "Reputational Impact"

## Slide 11

- Highlighted (yellow): "*The MTPD is the period of time after which the disruption of a business process would create *The MTPD is the period of time after which th disruption of a business process would create an intolerable impact to the organization. disruption of a business process would cr an intolerable impact to the organization."
  My comment: How do you fill in the sheet?
  
  For each activity of the emergency room (triage, medical examination, results, hospitalisation or discharge):
  1. fill the grid: rows = 5 types of impact, columns = 0-2 h, 2-4 h, 4-8 h, 8-12 h, 1 day, 3 days;
  2. MTPD = the first time slot where one impact becomes intolerable (High), with the justification written down;
  3. peak periods (when the impact would be worse: night, weekend, winter);
  4. inclusion in the BCP (yes/no) and business continuity impact;
  5. interdependencies with the other ED activities and with the other departments.
  
  The pasted diagram is a filled-in example for triage, with hypothetical (ipotetici) values: it shows the logic, it is not the official solution.
- Comment on an area at the bottom right: filled-in example (hypothetical values) for the triage activity: impact grid, MTPD with justification, critical resources and BC solutions

## Slide 12

- Comment pinned at the top right: Second part of the sheet
  
  For each activity: the critical resources split into equipment, staff, IT application, supplier, and the suggested BC solutions.
  The strategies for each type of resource are in the module 2 slides (33-36): people (staff step in, relocate staff...), buildings, information and data (replicate, restore, recreate, paper records), suppliers.
  
  Example: triage without software -> paper records with colour codes.
