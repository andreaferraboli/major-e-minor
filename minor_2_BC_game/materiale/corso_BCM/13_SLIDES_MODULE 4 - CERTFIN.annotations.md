# My annotations on 13_SLIDES_MODULE 4 - CERTFIN.pdf

Highlights and comments I made on the slides of 13_SLIDES_MODULE 4 - CERTFIN.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 3

- Comment on an area at the middle right: who does what in a red teaming exercise (slides 15-16): board, white team as referee (arbitro), red attacks, blue defends, purple and advisor optional. the numbers are the order of the phases

## Slide 4

- Highlighted (yellow): "CERTFin – Italian Financial CERT is a public-private partnership initiative targeted to enhance both the ability CERTFin – Italian Financial CERT is a public-private partnership initiative targeted to enhance both the ability of banking and financial operators to manage cyber risks partnership initiative targeted to enhance both the ability of banking and financial operators to manage cyber risks and the cyber resilience in the Italian financial system of banking and financial operators to manage cybe and the cyber resilience in the Italian financial system."
  My comment: CERT = Computer Emergency Response Team. CERTFin = the CERT of the Italian financial sector, public-private partnership (partenariato pubblico-privato) of ABI Lab, Banca d'Italia and the operators, born on 1 january 2017
- Highlighted (green): "The participation to CERTFin is open, on a voluntary base, operator of the national banking and financial sector:"
  My comment: voluntary (volontaria): no law obliges a bank to join

## Slide 5

- Highlighted (yellow): "r Knowledg urity Aware FinISAC rgency Ce at Intellig U Project warenes ess Conti er Insura AI HUB"
  My comment: ISAC = Information Sharing and Analysis Center: a sector community that exchanges information on threats and attacks
- Highlighted (yellow): "articipation in U Realization of Research Center Working Group mmunity period ngs facing fraud Collecting and Real Time Supporting the lysis and defini Working Group icipation in cts instrum ealization o dical aware search Cen focused on orking Grou focused on munity peri s facing fra s analysis b ollecting an Real Time nfosharing upporting th olution proc sis and defi f the Threa orking Grou ocused on A ects instrume e improveme odical aware campaigns esearch Cent focused on ness Contin Working Grou focused on urance Mark gs facing frau s analysis bu egulatory an Real Time Infosharing hrough MISP olution proce hen an incide of the Threat scape Scenar ocused on A pplied to Cyb he improvemen rvices and skil campaigns or the final use focused on siness Continu focused on surance Marke ks analysis but regulatory and hnlogical insig Infosharing through MISP hen an inciden occurs dscape Scenari the pplied to Cybe Security"
  My comment: MISP = Malware Information Sharing Platform: open source platform to share indicators of compromise (IOC, indizi di compromissione: bad IPs, file hashes, domains) between organisations
- Highlighted (green): "articipation in U Realization of Research Center Working Group mmunity period ngs facing fraud Collecting and Real Time Supporting the esolution proces lysis and defini of the Threat Working Group Participation in UE rojects instrumenta Realization of eriodical awarenes Research Center focused on Working Group focused on ommunity periodic tings facing frauds acks analysis but a Real Time Infosharing Supporting the resolution process when an incident nalysis and definitio of the Threat ndscape Scenario f Working Group focused on AI rojects instrument the improvement eriodical awarenes campaigns focused on Business Continuity focused on Insurance Market tings facing frauds acks analysis but a regulatory and Infosharing through MISP resolution process when an incident occurs of the Threat ndscape Scenario f the focused on AI applied to Cyber mprove ces and ampaign he final ess Cont ance M analysis ulatory ogical in ough M n an inc occurs ape Scen the Financia ied to C Security"
  My comment: emergency center: it helps with the response, not only with sharing

## Slide 6

- Comment pinned at the top right: How to read the MISP architecture
  
  1. Centre: the MISP instance of CERTFin.
  2. In: external threat intelligence feeds (other CERTs, CIRCL, financial groups), plus reports from the constituency (the members) and from the international network.
  3. Out: to the MISP instances of the members, to 'MISP as a service' for members without their own instance, and to a TAXII feed (STIX/TAXII = standard format and protocol to exchange threat intelligence automatically).
  
  Numbers: 17 million IOC shared, 320k events managed.
  So: CERTFin is a hub (snodo): one bank sees an attack, all the others get the indicators.

## Slide 7

- Highlighted (yellow): "Reports sent to individual banks about threats, possible Reports sent to individu about threats, possible compromises or specifi about threats, possible compromises or specific network vulnerabilities compromises or specifi network vulnerabilities"
  My comment: besides the alerts for everyone, targeted reports (segnalazioni mirate) to a single bank: e.g. 'one of your IPs is in a botnet'

## Slide 8

- Comment pinned at the top right: How to read the network
  
  CERTFin (centre) is linked to seven groups:
  1. LEA = Law Enforcement Agencies (forze dell'ordine), e.g. Europol EC3 and the Italian postal police CNAIPIC.
  2. International CERTs of other countries.
  3. National competence centres, e.g. the national CSIRT, MEF, CINI.
  4. International communities, e.g. FIRST.
  5. International organisations, e.g. SWIFT, ENISA, the G7 cyber expert group.
  6. Telco providers (TIM, Vodafone, Wind Tre...), because attacks pass through their networks.
  7. The constituency: the Italian members.
  
  So: information comes from many sides and is passed to the banks.

## Slide 9

- Highlighted (yellow): "Setup a Financial CERTs global infosharing network"
  My comment: next step: link the financial CERTs of all countries, because attackers do not stop at borders (confini). the map is only a picture, it does not show real links

## Slide 10

- Highlighted (yellow): "Reduce response time to block attacks"
  My comment: benefit: if one bank sees an attack, the others block it before it arrives
- Highlighted (green): "Lack of trust in sharing relevant information"
  My comment: Why is trust the first barrier?
  
  The benefit of infosharing is collective (everyone defends better), the cost is individual: you admit you were hit, with reputational and legal risk.
  
  Example: Bank A finds a phishing kit with its logo. If it shares it, Banks B and C block it in minutes. But Bank A fears that the news reaches the press.
  
  Then come data quality, coordination and legal limits on data property between states.
  So: same barrier seen in the governance of critical infrastructures (CIPR slide 48).
- Highlighted (pink): "Legal barriers within and across States (data property)"
  My comment: data property (proprietà dei dati): who owns the data, and if it can leave the country

## Slide 11

- Highlighted (yellow): "Definition of an advanced methodology of Threat Scenario Identification, capable of collecting relevant data for the financial sector, useful for identifying cyber risk scenarios Definition of an advanced methodology of Threat Scenario Identification, capable of collecting relevant data for the financial sector, useful for identifying cyber risk scenarios that are as realistic as possible; collecting relevant data for the f that are as realistic as possible;"
  My comment: REDFin = EU project of CERTFin: a method for realistic threat scenarios, then table-top and red teaming in line with national and European resilience strategies
- Highlighted (green): "The setting up and the implementation of Cyber Table-Top exercises and Red Teaming activities, consistent with national and European cyber resilience strategies for financial The settin activities, operators"
  My comment: the two exercises of the next slides

## Slide 12

- Highlighted (yellow): "Cyber Table-top are discussion-based cyber exercises aimed at testing, in a simulated way, cyber incident response and business continuity plans. Cyber Table-top are discussion-based cyber exercises aimed at testin simulated way, cyber incident response and business continuity plans."
  My comment: What is the difference between table-top and red teaming?
  
  Table-top = a discussion on a simulated scenario. Managers and security team train decisions and communication, no system is touched.
  Red teaming = a real simulated attack, run by ethical hackers on people, processes and technology, to see if the defences hold against an unknown attacker.
  
  In practice: the first checks the plans, the second checks the defences.
- Highlighted (green): "olders involved for managing events of cyber crisis or stakeholders are typically middle and top managers and rom the internal information security team. emergency; stakeholders are typically middle and top personnel from the internal information security team."
- Highlighted (pink): "communications for convene the crisis the employees and external committee in a timely manner."
  My comment: convene (convocare) on time: often the first thing that goes wrong

## Slide 13

- Highlighted (green): "Allow participants to become familiar with the roles and activities in crisis/incident scenario, increasing the general level of knowledge and Allow participants to bec crisis/incident scenario, awareness."
  My comment: in a real crisis there is no time to read your role for the first time
- Highlighted (yellow): "Improve communication and coordination skills during the crisis response phase. Improv phase."

## Slide 14

- Highlighted (yellow): "Red Teaming is an exercise, reflecting real-world conditions, conducted as a simulated adversarial attempt to compromise organisational activities and/or business processes in order to provide an Red Teaming is an exercise, reflecting real-world conditions, conducted as a attempt to compromise organisational activities and/or business processes assessment of the security capability of the information system and organis"
  My comment: definition from the FSB (Financial Stability Board) cyber lexicon
- Highlighted (green): "Physical: buildings, desks, and IT physical infrastructure;"
  My comment: three layers (livelli): physical, people, cyber
- Highlighted (green): "People: employees, customers, clients, and third parties;"
- Highlighted (green): "Cyber: all the technological assets er computer networks) and the pro"
- Highlighted (pink): "e test strongly depends on the extent of the layers in which the Red It is important to identify a fair balance between test extent and the Teaming is carri overall duration"
  My comment: more layers = more realistic test, but longer and more expensive

## Slide 15

- Comment pinned at the top right: See the diagram pasted on slide 3: who does what in red teaming and in which order (testing, slide 16).
- Highlighted (yellow): "Red Team"
  My comment: attacks: attack plan and final report
- Highlighted (green): "Blue Team"
  My comment: defends: it is the real defence of the organisation (in frameworks like TIBER-EU it usually does not know it is a test), at the end it writes the blue team report
- Highlighted (pink): "White Team"
  My comment: white team: the referee (arbitro). agrees the scope, manages the risks of the test, coordinates red and blue, enforces the rules
- Highlighted (blue): "Purple Team"
  My comment: purple team (optional): red + internal people, called only if the red team fails to exploit the vulnerabilities
- Highlighted (blue): "TI provider"
  My comment: TI = Threat Intelligence: writes the targeted threat scenario on which the red team builds the attack

## Slide 16

- Comment pinned at the top right: How to read the testing phase
  
  Left, three steps:
  1. Producing intelligence: the TI provider prepares the targeted threat scenario.
  2. RT test planning: the red team writes the test plan.
  3. RT execution: red team attacks, blue team defends, white team controls, purple if needed.
  
  Right, the circle: the target system in layers, with known and unknown entry points and vulnerabilities. The red team tries to reach the 'target information' in the centre, also with unknown attack vectors (vettori di attacco).
  So: the test is worth it because it looks for what you don't know yet.
