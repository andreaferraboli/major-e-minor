# My annotations on 13_ESERCIZIO_MODULE 4 - SIMULATION_2025- da inviare.pdf

Highlights and comments I made on the slides of 13_ESERCIZIO_MODULE 4 - SIMULATION_2025- da inviare.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 1

- Comment pinned at the top right: slide 2025, da ricontrollare quando esce la versione nuova (lezione 13 del 10 novembre 2026, Crisis Management Practice Session con ABI Lab e CERTFin). what is indicator of compromised, they collect an attack or a vulnerability from a bank and they share all across the community. table top test, we imagine an events a injact, we try to figure it out what you will do

## Slide 2

- Comment on an area at the centre: the simulation in one line: the six injects with time, receiver and right move. the red one is the moment of the data breach (72 hours GDPR)

## Slide 3

- Highlighted (yellow): "Simulate the involvement of different stakeholders in the crisis/incident management process, to exercise the decision-making and the response Simulate the involvement of different stakeholders in the crisis/incident management process, to exercise the decision-making and the response capacity of the group during these types of events. management process, to exercise the decisio capacity of the group during these types of events."
  My comment: it is a simulation (module 3 slide 38), not a simple table-top: the scenario evolves with injects and you decide under time pressure

## Slide 4

- Highlighted (yellow): "An accelerated clock will be used to show the evolution of events. occurring” will be displayed."
  My comment: accelerated clock (orologio accelerato): one day of crisis in a few hours
- Highlighted (green): "Injects explaining “something An accelerated clock will b occurring” will be displayed."
  My comment: inject = a message that moves the scenario forward, sent to a precise receiver (IT, communication, DPO...)

## Slide 5

- Highlighted (yellow): "the hospital has to guarantee the protection of the personal patients. Legal constraints: the hosp information of all the patients."
  My comment: GDPR constraint (vincolo): patient data are sensitive, so a data breach here weighs a lot
- Highlighted (green): "the hospital has outsourced the servers to an external data Centre provider, es remotely the entire platform. IT system: the hospital has outsourced th but manages remotely the entire platform."
  My comment: third-party dependency: it anticipates the supply chain problem of inject 5
- Highlighted (pink): "e is in place to manage adverse Currently, just one department events. Business Continuity projec (intensive care) has BC Plan in place."
  My comment: the weak point: BC is still a project, only intensive care has a plan

## Slide 6

- Highlighted (yellow): "Dep. Emergency- Urgency Area ep. Emergency Urgency Area"
  My comment: the emergency department of the BIA exercise sits here. the attack hits the booking system, which serves all departments

## Slide 7

- Highlighted (green): "egrated with the existing chatbot. PoliMedical has partnered with ITProv, anaging the maintenance services of th"
  My comment: remember this name: the supplier comes back in inject 5
- Highlighted (yellow): "tems, detects an abnormal n databases suspicious activity on the PoliMedical's network. Specifically, an abnorm traffic flow and multiple access attempts to some production databases related to Accreditation and Booking system and the customer registry"
  My comment: first weak signal (segnale debole): it is detection, not yet a confirmed incident

## Slide 8

- Highlighted (pink): "Uncoordinated system shutd Premature customer/media notification Premature c notification Actions that"
  My comment: speaking before you know creates panic and useless reputational damage
- Highlighted (yellow): "Coordinate containment with ITProv Escalate to SOC / BC Manager / Line Manager Escalate t Manager"
  My comment: SOC = Security Operations Center
- Highlighted (green): "notification Actions that destroy evidence"
  My comment: e.g. switching off or reinstalling the servers: you lose the logs for forensics (analisi forense)

## Slide 9

- Highlighted (yellow): "of the Accreditation and Booking system: it has been found that the system is unable to send push notifications/OTPs to the mobile phones of some customers via the PoliMed mobile application for the system is unable to send phones of some customers Accreditation and Booking a"
  My comment: OTP = One-Time Password: without the OTP patients cannot log into the booking app

## Slide 10

- Highlighted (yellow): "assessment Activate DR plan without evidence of systemic outage Activat outage Assum"
  My comment: DR (Disaster Recovery) is activated on evidence, not as a reflex: proportional escalation
- Highlighted (green): "Key Takeaways Understand dependencies between mobile app, OTP provider and backend Understand dependen provider and backend Avoid premature exter"
  My comment: the fault can be in any link of the chain, not only in the new release

## Slide 11

- Highlighted (yellow): "onally, Customer Service forwards reports of SMShing attempts to the Customers have received the following SMS on their mobile phones: er: PoliMedical"
  My comment: smishing = phishing via SMS. the link db-info-utenza.com is not the hospital's domain: typical sign of a scam (truffa)

## Slide 12

- Highlighted (yellow): "Activate SOC to block/bring down the fraudulent domain Activate domain Verify S"
  My comment: takedown (rimozione) of the fake domain
- Highlighted (pink): "Ignore SMShing reports or delay investigation Communicate externally without Crisis Committee approval Commun approval"
  My comment: one voice: every external message passes through the committee
- Highlighted (green): "Team Inform authorities (law enforcement, ACN)"
  My comment: ACN = Agenzia per la Cybersicurezza Nazionale, the Italian cyber agency. for entities under NIS2 (healthcare is) the deadlines are short: early warning within 24 hours and notification within 72 hours (NIS2 directive, art. 23; lecture 20 of 3 december)

## Slide 13

- Highlighted (yellow): "us activities are The malware has le phone caused by malware that has spread within the corporate network. The malw corrupted 10% of the records in the database containing the mobile phone identification codes used for sending OTPs and exfiltrated approximately 20 corrupted 10% of the records in the database containing the mobile phone identification codes used for sending OTPs and exfiltrated approximately 20% of the customer registry system records. These records include personal data such as identification codes used for send customer registry system records. names, surnames, email addresse"
  My comment: two different damages: corruption = integrity (10% of the OTP records), exfiltration (furto di dati) = confidentiality (20% of the registry). exfiltration of personal data is a GDPR data breach

## Slide 14

- Highlighted (yellow): "Best Responses Notify Data Protection Authority (as required under GDPR Art. 33) Notify Data Pr GDPR Art. 33) Evaluate notif"
  My comment: GDPR art. 33: notify the privacy authority (Garante) within 72 hours from when the controller becomes aware of the breach, if there is a risk for people. art. 34: tell the people involved if the risk is high. exam number: 72 hours
- Highlighted (green): "Worst Responses Inform patients that there has been no disclosure (false reassurance) Inform patients tha (false reassurance) Destroy evidence by"
  My comment: the worst answer: false reassurance (rassicurazione), then the truth comes out and the reputational and legal damage doubles
- Highlighted (pink): "preservation and forensics Ensure clear separation of DPO vs Technical responsibilities Ensure clear sep responsibilities"
  My comment: DPO = Data Protection Officer: decides on privacy duties, IT on technical containment

## Slide 15

- Highlighted (yellow): "Meanwhile, from the analysis of logs and IOCs conducted by Security, it emerges t the malware was transferred by a consultant/developer from the company ITProv during the integration of AI into the existing chatbot. The Security team, with the the malware was transferred by a consultant/develop during the integration of AI into the existing chatbot. support of Procurement, contacts ITProv for further in"
  My comment: supply chain attack through a supplier: it is the non-employee insider of Maccarrone's slide 38, and the supply chain theme of SolarWinds (lecture 1)

## Slide 16

- Highlighted (green): "consequences Publicly blame ITProv before investigation is completed Publicly bla completed Ignore pati"
  My comment: blaming in public before the proof is a legal and reputational risk
- Highlighted (yellow): "stakeholders Engage cyber insurance provider according to policy Investigate supply-chain breach involving ITProv"
  My comment: the policy (polizza) must be activated as the contract says and with evidence: one more reason to keep the logs

## Slide 17

- Highlighted (yellow): "it was not possible to reverse all the fraudulent payment against the defrauded customers, who are threatening le Additionally, it was not possible to reverse all the fraudulent payment transactions against the defrauded customers, who are threatening legal action against PoliMedical. transactions against the de action against PoliMedical."
  My comment: residual impacts: legal, financial, reputational. the technical crisis is over, the business crisis is not

## Slide 18

- Highlighted (yellow): "Best Responses Conduct a full post-incident review and formalize lessons learned Conduct a full po lessons learned Implement adva"
  My comment: post incident review: one of the reviews of module 3 (slide 48)
- Highlighted (green): "Destroy or alter evidence Fire the CISO as a reactive measure Suspend improvements due to cost"
  My comment: scapegoat (capro espiatorio): the opposite of what Reason teaches, the latent holes stay
- Highlighted (pink): "Explore options for cyber insurance claims Review contractual arrangements with third-party providers Review co providers Implemen"
  My comment: e.g. security clauses and audit rights in the ITProv contract

## Slide 20

- Highlighted (green): "the gaps? Were decision-making responsibilities clear throughout all injections? Did we preserve evidence properly and comply with GDPR and legal ob"
  My comment: who decides what: the theme of the response structure in module 3
- Highlighted (yellow): "Were decision-making responsibilities clear throughout all injections? Did we preserve evidence properly and comply with GDPR and legal obligations? What could be improved in the crisis governance, documentation, or readiness?"
  My comment: logs kept + Garante notified within 72 hours: the two checks of inject 4

## Slide 21

- Comment pinned at the top right: Link with HRO (class 9):
  1. deference to expertise: the one who knows decides (SOC, DPO);
  2. preoccupation with failure: the weak signals of inject 1;
  3. commitment to resilience: keep the service going while you contain.
  See the timeline diagram pasted on slide 2.
- Highlighted (yellow): "Containment must be evidence-based; avoid disruptive or panic-driven decisions."
  My comment: the sentence that sums up all the 'worst responses'
- Highlighted (green): "Vendor and supply-chain risks require continuous oversight and contractual clarity."
- Highlighted (pink): "Every crisis must end with formalized lessons and long-term improvements."
