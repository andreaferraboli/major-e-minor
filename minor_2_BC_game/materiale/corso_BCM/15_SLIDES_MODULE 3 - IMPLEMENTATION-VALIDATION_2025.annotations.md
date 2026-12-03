# My annotations on 15_SLIDES_MODULE 3 - IMPLEMENTATION-VALIDATION_2025.pdf

Highlights and comments I made on the slides of 15_SLIDES_MODULE 3 - IMPLEMENTATION-VALIDATION_2025.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 1

- Comment pinned at the top right: slides of 2025, check again when the new version comes out (lecture 15 of 17 november 2026, BCM Implementation & Validation)

## Slide 2

- Comment on an area at the middle right: the four phases of BCM with the output of each: this module covers 3 and 4. the dashed arrow says it is a cycle

## Slide 3

- Highlighted (yellow): "Enabling solutions implements the agreed BC solutions, designs a response structure Enabling solutions implements the agreed BC solutions, designs a response structure to mobilise resources and deploy during an BC solutions, designs a response structure to mobilise resources and deploy during an incident, together with developing BC plans to mobilise resources and deploy during an incident, together with developing BC plans that detail the response activities and"
  My comment: three things: put in place the solutions chosen in solutions design, build the response structure (who does what in the crisis), write the plans

## Slide 4

- Highlighted (yellow): "The BCP outlines the procedures an organisation has to implement to The BCP outlines the procedures a organisation has to implement to continue the business operations organisation has to implement to continue the business operations in the event of a disruption. continue the business ope the event of a disruption."
  My comment: The thread (filo) of the BCM modules, one line per phase:
  1. analysis (module 2): BIA + RA -> prioritised activities, MTPD, RTO, RPO, critical resources, unacceptable risks;
  2. solutions design (module 2): strategies for people, sites, data, suppliers -> approved solutions;
  3. enabling solutions (this module): response structure + plans (BCP);
  4. validation (this module): exercising, maintenance, review -> back to analysis.
  See the diagram pasted on slide 2.

## Slide 5

- Highlighted (pink): "Implementing the BC solutions designed in the previous phase Implementing the BC solutions designed in the previous phase"
  My comment: the solutions of module 2 become real: contracts, backup sites, stocks
- Highlighted (yellow): "Designing the response structure responsible of Designing the response structure responsible of implementing the BC ucture responsible of implementing the BC solutions ng the BC solutions"
- Highlighted (green): "Developing BC plans which document the activities and Developing BC plans which document the activities and procedures that response te document the activities and procedures that response team should follow procedures th should follow"

## Slide 6

- Highlighted (yellow): "Validate the solutions Validate th solutions"
  My comment: step 7: you must test a solution before you count on it
- Highlighted (green): "Identify lessons learned ntify less learned"
  My comment: lessons learned (lezioni apprese): what went well and badly, fed back into the plans

## Slide 7

- Highlighted (green): "Drafting of the Strategic Plans Draftin Plans"
  My comment: plans follow the same three levels as the teams: strategic, tactical, operational (slide 21)
- Highlighted (yellow): "Implementation of the necessary measures Implementation of the necessary measures and solutions to supp necessary measures and solutions to support the identified continuity and solutions to suppor the identified continuity strategy the ident strategy"
  My comment: the three blocks of enabling solutions: response structure, measures and solutions, plans

## Slide 8

- Highlighted (yellow): "mented and well understood mechanism for responding to an incident, regardless of its The response structure establishes command, control, and communication system to he organization manage the incident and minimize the impact of the disruption. cause. The response structure establishes command, control, and communication syste help the organization manage the incident and minimize the impact of the disruption."
  My comment: the 3 C: command, control, communication
- Highlighted (green): "main and alternates members roles and responsibilities"
  My comment: always a substitute (sostituto) for each role

## Slide 9

- Highlighted (green): "assess the impact against pre-defined thresholds that justify initiation of a formal response assess the impact a formal response"
  My comment: thresholds (soglie) decided in advance avoid both a late response and panic (PoliMedical simulation: escalation in proportion to the event)
- Highlighted (yellow): "establish priorities (using life safety as the first priority)"
  My comment: people first, always: it is the ISO 22301 requirement to remember
- Highlighted (pink): "communicate with relevant interested parties, authorities and the media"

## Slide 10

- Highlighted (yellow): "Led by top management"
  My comment: Strategic, tactical, operational: what does each level do?
  
  - strategic team: top management, decides on issues with global impact (reputation, survival of the company, external communication);
  - tactical team: coordinates when several operational teams are involved, it is the bridge (ponte) and reports to the strategic level;
  - operational team: manages the crisis on the ground and runs the plans.
  
  Example: ransomware in a multinational. Strategic = central crisis committee (CEO, CFO, legal, communication). Tactical = regional committee that coordinates the hit sites. Operational = IT and plant teams that restore the systems.
  
  In practice: BC manager and communication support all levels.
- Highlighted (green): "Coordinate the response when more operational teams are involved"
- Highlighted (pink): "Deal with the crisis guaranteeing the implementation of the plans"

## Slide 11

- Comment pinned at the top right: How does it change with size? (BCI GPG 7)
  
  1. Small organisation, one site: the whole response structure can be a single team.
  2. Medium: strategic and tactical can be one team, plus one operational team for each business unit with prioritised activities (separate teams for emergency response, IT recovery, production).
  3. Large: a dedicated strategic team, one or more tactical teams (they support the strategic one, coordinate the operational ones, pass on directives and consolidate (consolidano) information) and the operational teams.
  
  So: you adapt the structure, you don't copy it.

## Slide 12

- Highlighted (yellow): "Central Crisis Committee Managers responsible of BC."
  My comment: strategic: global crises
- Highlighted (green): "Regional Crisis Committees Managers at the regional level."
  My comment: tactical: regional coordination
- Highlighted (pink): "Incident Response Teams in charge of managing a crisis,"
  My comment: operational: they run the BC plans

## Slide 13

- Highlighted (yellow): "Some of these members could be involved according to the specific crisis occurred. Some of these members could to the specific crisis occurred."
  My comment: the committee is formed according to the crisis: for a cyber attack IT/IS and legal join, for a flood (alluvione) facility and HSE

## Slide 14

- Highlighted (yellow): "Regional Crisis Committees main roles per each region"
  My comment: tactical level: same functions as the central committee but for one region
- Highlighted (green): "Internal/external communications Managers of main critical processes (e.g., manufacturing, operations, service & mai Managers of main critical processes (e.g., manufacturing, operations, service & maintenance) Procurement"
  My comment: new here: the owners of the critical processes, because at this level you coordinate the real work

## Slide 15

- Highlighted (yellow): "Incident Response Teams main roles"
  My comment: operational level: the people on site who execute the plans
- Highlighted (green): "IT/IS Referents of processes present on the site such as: • Manufacturing"
  My comment: each site has its own team, made of the referents (referenti) of the processes that run there

## Slide 16

- Highlighted (yellow): "The necessary number and types of teams within the organization,"
  My comment: what the design of the response structure must decide
- Highlighted (green): "The interconnections between the teams,"
- Highlighted (pink): "The roles, responsibilities, and authority assigned to each team and its members."
  My comment: authority = who can decide what, e.g. who can spend money or shut down a plant

## Slide 17

- Highlighted (yellow): "The organization should be the central source of information demonstrating the situation is under control. The organizat under control."
  My comment: if you don't speak, social media speak for you (inject 3 of the simulation)
- Highlighted (green): "A spokesperson is usually appointed to manage communications with the media and social media. He/she represents the central source of truth for the organization. A spok media."
  My comment: one spokesperson (portavoce) = one version of the facts

## Slide 18

- Highlighted (pink): "The BC plan is “documented information that guides an organization to respond to a disruption and resume, recover and restore the delivery of products and services consistent with its e BC plan is “documented information that guides an organization to respond to a disrupt and resume, recover and restore the delivery of products and services consistent with its business continuity objectives” nd restore the delivery of produc business continuity objectives”"
  My comment: ISO 22301:2019 definition, learn it
- Highlighted (yellow): "Direct: providing clear, action-oriented, time-based instruction"
  My comment: e.g. 'within 30 minutes the IT manager isolates the OT network', not 'consider the possibility of...'
- Highlighted (green): "Adaptable: enable the organization to respond to a wide range of incidents, including those that the organization may not have anticipated"

## Slide 19

- Comment pinned at the top right: The 5 questions every plan must answer:
  1. WHO: who is responsible for the recovery actions.
  2. WHERE: where you go to continue (alternate site, smart working).
  3. WHAT: what you need (people, data, equipment).
  4. WHEN: by when (the RTOs).
  5. HOW: how (recovery procedures and return to normal).

## Slide 20

- Highlighted (yellow): "Prioritised activities and related time frames and thresholds for activating the response"
  My comment: this is where the RTOs and thresholds of the BIA end up
- Highlighted (green): "Procedures for standing down the team and organization once the incident has been resolved"
  My comment: stand down = officially close the crisis and dissolve (sciogliere) the team

## Slide 21

- Highlighted (yellow): "Strategic plan (e.g., Crisis"
  My comment: crises that need a strategic response, e.g. crisis management and crisis communication plan
- Highlighted (pink): "Operational plan (e.g., site business"
  My comment: how to continue when site, people, technology or suppliers are missing, e.g. site BC plan
- Highlighted (blue): "Scenario specific plan"
  My comment: plans for precise situations, e.g. pandemic or cyber incident response plan, often asked by regulators or customers
- Highlighted (green): "Tactical plan (e.g., alternative w"
  My comment: coordination between several operational teams, e.g. alternate work area plan, procurement (acquisti) plan

## Slide 22

- Highlighted (yellow): "Key Purpose Provides frameworks for handling all crises, both anticipated and unanticipated."
  My comment: strategic plans stay general on purpose, they must work also for crises nobody imagined

## Slide 23

- Highlighted (yellow): "ncepts and Considerations Providing an interface between the strategic and the operational teams. Reviewing and consolidating operational reports and providing updates"
  My comment: tactical = the bridge: orders go down, information goes up

## Slide 24

- Highlighted (yellow): "neral Principles Protect people, property, and the environment. Support the recovery of prioritized activities."
  My comment: same order of priority as slide 9: life safety first
- Highlighted (green): "Use standardized templates with flexibility for specific needs. Conduct post-incident reviews and adapt plans during significant organizational changes. Conduct changes."

## Slide 25

- Highlighted (yellow): "Crisis management plan"
  My comment: strategic, owner = crisis management team leader
- Highlighted (green): "Crisis communications plan"
  My comment: strategic too: communication is a top management issue, owner = PR or communications manager
- Highlighted (pink): "Alternate work area plan"
  My comment: tactical: prepare other facilities, remote work included

## Slide 26

- Highlighted (yellow): "Technology recovery plan"
  My comment: in fact it is the DR (Disaster Recovery) plan: networks, applications, data, telecommunications. owner = ICT manager

## Slide 27

- Highlighted (yellow): "Warning plan"
  My comment: how to alert (avvisare) people so they can protect themselves or join the response
- Highlighted (green): "Describes how to return the business processes to a normal state from the temporary measures deployed during the response to the disruption."
  My comment: recovery plan = from the workaround back to business as usual (BAU)
- Highlighted (pink): "Pandemic plan"
  My comment: scenario specific, covid made it popular

## Slide 28

- Highlighted (yellow): "Cyber incident response plan"
  My comment: scenario-specific plan for systems or data compromised at technical level, owner = information security manager. it works together with BCP and crisis plan: the technical team restores, the BCP keeps the business running in the meantime

## Slide 29

- Highlighted (yellow): "Activation Recovery s"
  My comment: who decides to start the plan, and on which trigger (soglia di attivazione)
- Highlighted (green): "Recovery solu Deactivation Post Incident"
- Highlighted (pink): "Communication flows Pre-written statements"
  My comment: press releases (comunicati) already written, to adapt: they save precious hours in the crisis

## Slide 30

- Highlighted (yellow): "y Objectives: Ensure consistent and effective communication internally and externally during a crisis. Stabilize the situation and align communication with organizational goals and"
  My comment: consistent (coerente) = employees, customers and press hear the same story
- Highlighted (green): "Enable the strategic team to manage and stabilize the crisis. Ensure communication compliance with legal and regulatory requirements. Conduct regular reviews, training, and post-crisis evaluations to enhance the"
  My comment: e.g. GDPR: notify the data breach to the authority within 72 hours

## Slide 31

- Highlighted (yellow): "Develop internal and external messages tailored to stakeholders. Create pre-written statements and answers to common questions for rapid deployment."
- Highlighted (green): "gistics Assign a designated spokesperson and brief them appropriately. Collaborate with external specialists to refine communication stra"
  My comment: brief = prepare them with the facts and the messages before they speak

## Slide 32

- Highlighted (yellow): "Take into account the new vulnerabilities emerged from the impacted resources. Take into account the ne the impacted resources."
  My comment: going back to BAU (Business As Usual) does not mean going back to before: if the attack came through a vulnerability, close it before you restart

## Slide 33

- Highlighted (yellow): "“Validation is the Professional P that confirms the established business continuity managem that confirms the established business continuity management system meets the objectives set o business continuity management system meets the objectives set out in the policy and enables the system meet in the policy organization t"
  My comment: validation = check that the BCMS really works, the last gear of the BCI cycle before going back to analysis
- Highlighted (green): "an effective and efficient awareness, exercising, maintenance, and review programme.”"
  My comment: the next slides go through exercising, maintenance and review one by one

## Slide 34

- Highlighted (pink): "Review: assessing"
  My comment: check if it works and improve it
- Highlighted (yellow): "Exercising: train for, as"
  My comment: train and try out
- Highlighted (green): "Maintenance: organizational B"
  My comment: keep up to date

## Slide 35

- Highlighted (yellow): "An organization’s continuity capability cannot be considered reliable or effective until it has been exercised. An organization’s continuity until it has been exercised."
  My comment: the moral to remember: a plan never tested is worth nothing
- Highlighted (green): "Evaluating the organization’s capability to undertake continuity activities and achieve the expected RTOs."
  My comment: the exercise checks that the RTOs can really be reached

## Slide 36

- Highlighted (yellow): "Review past exercises"
  My comment: you start from what went wrong last time
- Highlighted (green): "Top agem Top management approval anageme approval"
  My comment: step 7: like the BIA, the programme needs the signature of top management because it costs time and money

## Slide 37

- Highlighted (yellow): "Exercising disponibili tutte le informazioni necessarie per l’utilizzo del piano?"
  My comment: Italian text left in the slide by mistake, it is the translation of the last point (information). you can ignore it
- Highlighted (yellow): "Timeliness: Can the procedures achieve the required RTO for each activity?"
  My comment: timeliness (tempestività): the key question of every exercise

## Slide 38

- Highlighted (green): "Simulation"
- Highlighted (pink): "Test"
- Highlighted (yellow): "Discussion-based"
  My comment: What is the difference between discussion-based, simulation and test?
  
  - discussion-based (e.g. table-top): you read and discuss the plan around a table, low pressure, it checks that the plan is complete and consistent;
  - simulation: a realistic scenario that evolves with injects, people must decide as if it were real (e.g. the PoliMedical simulation of module 4);
  - test: you really run pieces of the plan, e.g. failover (passaggio) to the backup site to measure the real RTO.
  
  So: cost and realism grow in this order.

## Slide 39

- Highlighted (yellow): "Discussion-based cyber exercise that focuses on existing tools used in an organization to identify and investigate probable cyber challenges in an informal and safe environment . -based cyber exercise that focuses on existing tools used in an organization to investigate probable cyber challenges in an informal and safe environment"
- Highlighted (green): "To drive out hidden weaknesses, errors, To drive out hidden weaknesses, errors, omissions and false weaknesses, errors, omissions and false assumptions issions and fa assumptions"
  My comment: drive out = bring to light (far emergere)

## Slide 40

- Highlighted (green): "Design"
  My comment: storyline, inject timeline, logistics
- Highlighted (blue): "Evaluation"
  My comment: lessons learned and recommendations
- Highlighted (yellow): "Planning"
  My comment: objectives and success criteria
- Highlighted (pink): "Execution"
  My comment: briefing, simulation, debriefing

## Slide 41

- Highlighted (yellow): "Hot debrief: done at the end of the exercise session;"
  My comment: hot = right away, while memories are fresh
- Highlighted (green): "Formal debrief: done within one week from the end of the exercise;"
  My comment: within a week, written

## Slide 42

- Highlighted (yellow): "Realism: Exercises should be as realistic as possible."
  My comment: too easy = false sense of safety

## Slide 43

- Highlighted (yellow): "Maintenance: the process to ensure organizational BC arrangements and plans remain relevant and operationally ready to respond. Maintenance: the process to ensure and operationally ready to respond."
  My comment: a plan with old phone numbers is useless in a crisis
- Highlighted (green): "It should be part of the business-as-usual processes keeping the organisation’s BCMS up to dated."

## Slide 44

- Highlighted (yellow): ". Proactive mode: the company functions take action in case of a change in the corporate organization."
  My comment: the functions report the change (e.g. HR says the referent is leaving)
- Highlighted (green): "Reactive mode: the BC function periodically checks and updates the Plans."
  My comment: the BC manager checks at fixed dates

## Slide 45

- Comment pinned at the top right: How to read this table
  
  Left: the function. Right: what it must tell the BC team when it changes.
  1. Organizations -> critical processes.
  2. Human Resources -> critical staff (who leaves, who arrives).
  3. Facilities -> critical sites.
  4. ICT -> critical applications.
  5. Procurement -> critical suppliers.
  
  So: this is the proactive mode of slide 44, each function owns a piece of the plan.

## Slide 46

- Highlighted (yellow): "maintenance activities should be embedded within the business as usual processes rather than being a separa To be effective, maintenance activities should organization’s business as usual processes that may be overlooked."
  My comment: embedded (integrate): e.g. the hiring process automatically updates the contact list of the plan

## Slide 47

- Highlighted (green): "Self-assessment"
- Highlighted (yellow): "Quality Assurance"
- Highlighted (pink): "Audit (internal and external) Audit (int external)"
  My comment: note: the slide writes ISO22301:2029, it is a typo (refuso) for 2019

## Slide 48

- Highlighted (green): "Management review Manag review"
  My comment: review by top management, required by ISO 22301
- Highlighted (yellow): "Post incident review Post in review"
  My comment: after a real incident: lessons learned

## Slide 49

- Highlighted (yellow): "➢BCM ( and Cyber Security) is not only an IT matter…"
  My comment: people, sites and suppliers count as much as servers
- Highlighted (green): "➢BCM is not just drafting of documents"
- Highlighted (pink): "➢BCM is not just about restoring assets"
