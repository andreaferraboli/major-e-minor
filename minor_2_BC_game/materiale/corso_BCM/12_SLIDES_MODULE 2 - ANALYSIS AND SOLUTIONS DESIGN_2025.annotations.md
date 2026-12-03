# My annotations on 12_SLIDES_MODULE 2 - ANALYSIS AND SOLUTIONS DESIGN_2025.pdf

Highlights and comments I made on the slides of 12_SLIDES_MODULE 2 - ANALYSIS AND SOLUTIONS DESIGN_2025.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 1

- Comment pinned at the top right: slides of 2025, check again when the new version comes out (lecture 12 of 29 october 2026, BCM Analysis & Design)

## Slide 3

- Comment pinned at the top right: How to read this picture (BCI Good Practice Guidelines, ed. 7)
  
  1. The big central gear is the BCMS cycle. In the middle there is 'embracing business continuity', that is the culture.
  2. Around it, the professional practices in order: establishing a BCMS -> analysis -> solutions design -> enabling solutions -> validation.
  3. The outer gears are the nearby disciplines the BCM must coordinate (coordinarsi) with: risk management, information security, crisis and emergency management, supply chain, physical security, health and safety, HR, communication.
  
  So: this module covers analysis and solutions design, module 3 covers enabling solutions and validation.

## Slide 4

- Highlighted (yellow): "Business Continuity: benefits"
  My comment: usually in banks and insurance for mandatory legal terms, industrial can do it to better handle situation
- Highlighted (yellow): "Improve the company resilience Organisations are better prepared to restore the business when a crisis occurs reducing the impacts of a disruption on the organization Organisations are better prepa disruption on the organization"
- Highlighted (pink): "Competitive advantage There are companies that require suppliers to have BC Plans in place even if this is not mandatory from regulations. The possibility to quickly recover from disruptions improves the competitive advantage. There are co regulations."
  My comment: competitive advantage (vantaggio competitivo): e.g. car makers ask their suppliers for a BCP, like Carware in the CIPR case

## Slide 5

- Highlighted (yellow): "A management system is “a set of interrelated or interacting elements of an organization to establish policies and objectives and processes to achieve those objectives” management system is “a set of interrelated or interacting elements of an o establish policies and objectives and processes to achieve those objectives”"
  My comment: same definition in all ISO management system standards (high-level structure, struttura comune): 27001, 22301, 9001

## Slide 6

- Highlighted (yellow): "BCMS is the management system aimed at establishing, implementing, maintaining and continually improving Business Continuity What does it mean to establish a BCMS? BCMS is the management syste improving Business Continuity"
  My comment: BCMS = Business Continuity Management System: a PDCA cycle (plan-do-check-act) applied to continuity
- Highlighted (green): "Define the scope efine th scope"
- Highlighted (pink): "Establish a Policy Establish a Policy"
- Highlighted (blue): "Monitor, review and improve the system Monitor, review and improve the system"

## Slide 7

- Highlighted (green): "scope"
  My comment: is important to define the priority
- Highlighted (yellow): "Define the boundaries of the BCMS (products and services to be included)"
  My comment: e.g. a hospital: emergency room and intensive care inside the boundaries (confini), the canteen (mensa) outside
- Highlighted (pink): "It is a documented information that should explain exclusions"
  My comment: if you leave something out you must write why

## Slide 8

- Highlighted (yellow): "Top management"
  My comment: try to spread the culture
- Highlighted (green): "Develop, coordinate and facilitate the BCMS; coord Develop, coordinate and facilitate the BCMS; coordinate the analysis activities, ensure facilitate the BCMS; coordinat the analysis activities, ensure maintenance of the BCMS the analysis activities, ensu maintenance of the BCMS"
  My comment: BC professionals: the BC manager
- Highlighted (pink): "Ensures that the plans t the BC objectives and Ensures that the plans meet the BC objectives and requirement bjectives and requirement"
  My comment: BC plan owner
- Highlighted (blue): "Responds to crisis executing the plan Responds to crisis executing the plans"
  My comment: incident response team

## Slide 9

- Highlighted (yellow): "Analysis"
  My comment: two analyze
- Highlighted (yellow): "Business Impact Analysis (BIA)"
  My comment: how much the interruption hurts, over time
- Highlighted (green): "Risk Assessment (RA)"
  My comment: how likely it is and from what: the RA of BCM looks at the risks of disruption (interruzione)

## Slide 10

- Highlighted (green): "process of analysing the impact over time of a disruption on the organization"
- Highlighted (pink): "Maximum Tolerable Period of Disruption (MTPD), the Recovery Time Objective (RTO) for the critical activities and the Recovery Point Objective (RPO) for data and information"
  My comment: most important terms
- Highlighted (yellow): "resources needed to deliver the critical activities"
  My comment: which are one which need to be restored

## Slide 11

- Highlighted (yellow): "Product and Service"
  My comment: you start here: which products and services have priority
- Highlighted (green): "Process"
  My comment: then the processes that make them, then the activities and their critical resources (the most detailed level)
- Highlighted (yellow): "Activity"
  My comment: connected to the process

## Slide 12

- Highlighted (yellow): "context and scope of the BIA"
  My comment: i focus maybe in one site, like london, and then i extend the analysis
- Highlighted (yellow): "Defining priorities of processes/ activities/ products/ services considering different Defining priorities of processes/ activitie products/ services considering different types of impact (e.g., financial, reputatio products/ services considering different types of impact (e.g., financial, reputational, legal, operational) and the related types of impact (e.g., financial, rep legal, operational) and the related thresholds (e.g., RTO, MTPD) legal, operational) and the re thresholds (e.g., RTO, MTPD)"
- Highlighted (green): "Performing the analysis and obtaining top management approval of the results Performing the analysis and obtaining management approval of the results"
  My comment: the BIA counts only if top management approves MTPD and RTO (slide 27)
- Highlighted (pink): "Conducting a periodic view of the BIA results Conducting a periodic review of the BIA results"
  My comment: ISO 22301 cl. 8.2.1: at planned intervals and when something important changes

## Slide 13

- Highlighted (green): "Maximum Tolerable Period of Disruption (MTPD)"
  My comment: how long you can survive?
- Highlighted (yellow): "The MTPD is “the time frame within which the impacts of not resuming activities would become unacceptable to the organization” The MTPD is “the time frame with unacceptable to the organization”"
  My comment: the longest time the organisation can stay down before the damage becomes unacceptable. the S-curve (curva a S) in the picture: little damage at the start, then it speeds up, the MTPD is the point where it crosses the threshold (soglia). e.g. Carware about 7 days

## Slide 14

- Highlighted (pink): "The RTO is “the time frame within the MTPD for resuming disrupted activities at a specified minimum acceptable capacity” (ISO 22301:2019)."
- Highlighted (green): "RTO is always less than the MTPD"
  My comment: What is the difference between MTPD, RTO and RPO?
  
  Three times not to confuse:
  - MTPD = how long the organisation can bear (sopportare) to be stopped. The impact decides it (BIA). It is a limit.
  - RTO = the target time to restart, at least at the minimum acceptable level (MBCO, Minimum Business Continuity Objective, ISO 22313:2014 cl. 8.2.2 note 4). It is a design target, always smaller than the MTPD, with a margin.
  - RPO = how much data you can afford to lose, that is how old the last backup can be. It looks back in time, not forward.
  
  Example: a bank, wire transfer service (bonifici). MTPD 4 h (after that, fines and lost customers), RTO 2 h (restart on the backup site), RPO 15 minutes (data copied every 15 minutes).
  
  Trap (trappola): the RTO is not the time to go back to 100%, it is the time to go back to the minimum acceptable level.
  
  So, for the exam: RTO < MTPD always; RPO = maximum allowable data loss.

## Slide 15

- Comment pinned at the top right: How to read the timeline
  
  1. Left of the disaster: the last backup was taken 5 hours before. Everything written after it is lost, so RPO = 5 h.
  2. Right of the disaster: services are back 2 hours later, so RTO = 2 h.
  
  Small RPO = frequent backups = more expensive (hot, warm, cold site, see the Carware case).
  In practice: RPO looks back to the last good data, RTO looks forward to the restart.
- Highlighted (yellow): "The RPO is “the point to which information used by an activity is restored to enable the activity to operate on resumption at pre-defined levels” The RPO is “the point to which information operate on resumption at pre-defined levels”"
  My comment: note: the slide says ISO 22301:2018, but the right version of the standard is 2019 (as in the other slides)
- Highlighted (yellow): "The RPO can also be described as the maximum allowable data loss"
  My comment: i do not have the data in 1 hour? is usually used for it utilities
- Comment on an area at the bottom right: RPO, RTO, MBCO and MTPD on the same timeline: the RPO looks back (lost data), RTO and MTPD look forward. RPO 5 h and RTO 2 h come from the slide, MTPD and MBCO are hypothetical (ipotetici)

## Slide 16

- Highlighted (yellow): "Financial impact"
  My comment: lost revenue (ricavi), extra costs, lost future revenue
- Highlighted (blue): "Legal, Regulatory & Contractual impact"
  My comment: e.g. contractual penalties (penali) of Carware with the car makers
- Highlighted (green): "Operational impact"
- Highlighted (pink): "Safety impact"
  My comment: people: in a hospital this is the impact that decides the MTPD

## Slide 17

- Highlighted (yellow): "Example of BIA Impact Evaluation"
  My comment: How do you use the scale?
  
  Each type of impact has 5 levels, with thresholds (soglie) written in advance by top management. Financial: 1 marginal under 1 M euro, 2 minor under 20 M, 3 moderate under 100 M, 4 major under 300 M, 5 relevant above 300 M.
  
  Then, for each activity and each time slot (1 hour, 1 day, 1 week...), you choose the level.
  
  The thresholds depend on the size of the company: for Carware (CIPR slide 67) high was already above 10 M.
  
  So: the same 50 M loss is moderate here and catastrophic for a small company.
- Comment pinned at the top right: i go to the process owner, i define the mtpd and than ask questions. the scale is important because it gives us order for restoring processes

## Slide 18

- Highlighted (green): "identify, analyse and evaluate the risks"
- Highlighted (yellow): "The organisation shall (ISO 27001):"
  My comment: watch out, mistake in the slide: these three requirements (identify the risks of disruption, analyse and evaluate them, decide which to treat) come from ISO 22301:2019, cl. 8.2.3 'Risk assessment', not from ISO 27001. The 22301 refers to ISO 31000 for the process

## Slide 19

- Highlighted (pink): "03 Evaluate the risks Eval risks"
  My comment: the unacceptable ones go to the solutions design phase
- Highlighted (yellow): "Identify and list a possible set of risk sources"
  My comment: there is a list or by experience, long list of threats
- Highlighted (green): "02 Perform the risk analysis Perform the risk analysis"
  My comment: likelihood (probabilità) x consequences

## Slide 20

- Highlighted (yellow): "BIA and RA execution"
  My comment: doing in parallel, and then we ask us if is critical

## Slide 21

- Highlighted (pink): "people, information and data, physical infrastructure, equipment, suppliers, transportation and logistics, finance"
- Highlighted (yellow): "The dependencies between the prioritised activities and the he dependencies between th prioritised activities and the ources needed to execute sh prioritised activities and the resources needed to execute shall be considered. s needed to exe be considered."
  My comment: dependency (dipendenza) chain: e.g. the activity needs the crm app, the app needs the data center, the data center needs power and a supplier

## Slide 22

- Comment pinned at the top right: How to read this map
  
  The five headings are the families of resources (famiglie di risorse) you map in the BIA for each critical activity:
  1. People: the staff you need.
  2. Buildings: where the process runs, including laboratories.
  3. Information & Data: IT systems, each with RTO and RPO.
  4. Equipment: for offices and for production.
  5. Suppliers: critical suppliers and consultants.
  
  So: it is the same list as slide 21, here grouped. The next two slides say what you collect for each family.
- Highlighted (green): "Critical uppliers Critical suppliers/ consultants suppliers/ consultants"
  My comment: also people outside the company count as a resource
- Highlighted (yellow): "IT systems RPO RTO"
  My comment: for every IT system you write down its RTO and RPO, the times of slides 14-15

## Slide 23

- Highlighted (yellow): "Referent of the critical activity (main and alternate)"
  My comment: always a substitute (sostituto): the main referent may be sick or unreachable
- Highlighted (pink): "People"
  My comment: are internal or external? who execute the processes? in case of crisis, which is the minimun number of people i need to restore the activities
- Highlighted (green): "T applications used for executing critical activities"
  My comment: which are the most important application i need to operate?
- Highlighted (green): "RTO business (defined by the process referent)"
  My comment: What is the difference between RTO business and RTO IT?
  
  RTO business = by when the process needs the application back (the people who use it say so). RTO IT = by when IT can really restore it (IT says so).
  
  Example: sales say the order app must be back in 4 hours, IT says it needs 24 hours. That is a gap (divario): you need a solution (backup site, manual workaround) or the business must accept it.
  
  So: this comparison is the bridge from BIA to solutions design.
- Highlighted (blue): "RTO defined by the IT referent"
  My comment: if it's more than the value given by the company you have to aware the company and they have to choose if accept it or implement some solutions to make it smaller

## Slide 24

- Highlighted (green): "Possibility to perform the activity without the supplier"
  My comment: if you can, the supplier is less critical
- Highlighted (yellow): "Tolerable time without the equipment/machineries"
  My comment: same logic as the MTPD, but for one machine

## Slide 25

- Comment pinned at the top right: usually the business manager define the priority, say to you start from milan and turin, the tactical business impact is that i go to the site and ask to the owner the list of processes and the for each process i go for operational business impact
- Highlighted (green): "Once the site is selected, the Once the site i selected, the processes tha selected, the processes that are part of the processes that are part of the perimeter of the are part of the perimeter of the analysis are erimeter of th analysis are identified analysis are identified"
  My comment: tactical BIA: which processes
- Highlighted (yellow): "Identification of the site for which Identification of the site for which processes will be the site for which processes will be analysed cesses wil analysed"
  My comment: strategic BIA: which site
- Highlighted (pink): "The BIA and RA are developed The BIA and RA are developed or each proces are developed for each process"
  My comment: operational BIA: analysis process by process

## Slide 26

- Highlighted (yellow): "the size, complexity and type of organisation"
  My comment: also budget
- Highlighted (green): "Questionnaires"
  My comment: tools, you train the people on business continuity and than they collect itself the data
- Highlighted (yellow): "Workshops"
  My comment: not usefull at all by experience
- Highlighted (pink): "Interviews"
  My comment: more common

## Slide 27

- Highlighted (yellow): "approve the timeframes identified for MTPD and RTO thus providing an overall picture; approve picture;"
  My comment: MTPD and RTO become official only when top management signs them, because they decide how much money goes to solutions
- Highlighted (green): "provide a formal approval of the BIA results."

## Slide 28

- Highlighted (green): "Specific risk assessment"
  My comment: lower impacts (reputational and legal Low)
- Comment pinned at the bottom right: you always choose the higher value
- Highlighted (yellow): "Security operation"
  My comment: the only activity with High financial impact and MTPD over 1 month: daily security operations are the most critical part of the cyber process

## Slide 29

- Highlighted (yellow): "it prioritizes the products, services, activities, and resources necessary to continue the execution of the operation even when a disruption occurs; it prioritizes the products, services, activities, and resou execution of the operation even when a disruption occurs;"
  My comment: this is the BIA part
- Highlighted (green): "it provides the inputs for the subsequent solutions design phase."
  My comment: output of analysis = input of solutions design

## Slide 30

- Highlighted (yellow): "Solutions Design is the Professional Practice that specifies how the organization will meet its BC requirements"
  My comment: per each critical resource which is the strategy or solution. is not possible have the 100% of restoring processes, there's always a minimun amount of processes cant'b be restored immediately
- Highlighted (yellow): "approved identifies able risks continuity requirements and identifies capabilities to mitigate unacceptable risks and single points of failure.” capabilities to mitigate una and single points of failure.”"
  My comment: single point of failure (punto unico di guasto): one element that, if it breaks, stops everything. like the order-1 minimal cut sets of the FTA (AC and S in the pumping system)

## Slide 31

- Highlighted (yellow): "Meet the requirements to continue and recover prioritized activities within the Meet the requirements to continue an recover prioritized activities within the identified time frames and agreed capa recover prioritized activities within the identified time frames and agreed capacity"
  My comment: that is, respect RTO and MBCO
- Highlighted (green): "Reduce the likelihood of disruption"
  My comment: before the event (prevention)
- Highlighted (blue): "Shorten the period of disruption"
  My comment: after the event (recovery)

## Slide 32

- Highlighted (yellow): "of the analysis phase, it is necessary to evaluate if strategies and It should be evaluated if the already existing recovery capabilities are are needed or if resources can be relocated to other areas. solutions adequate,"
  My comment: first look at what already exists (e.g. Carware already has a cold site), then decide whether to invest
- Highlighted (green): "The solutions identified should be approved by the Top Management."

## Slide 33

- Highlighted (yellow): "People unavailability (B"
- Highlighted (green): "Staff take over"
  My comment: generic staff that takes over (subentra), not experts
- Highlighted (blue): "Employ external resources Employ ex resources"
  My comment: contractors and suppliers
- Highlighted (yellow): "Staff step in"
  My comment: i call someone expert in another site, in company usually have a lot of people that can be called
- Highlighted (pink): "Relocate staff"
  My comment: you move people who work on activities with a long RTO

## Slide 34

- Comment pinned at the top: when the ai will improve the notes is better to study this type of knowledge starting from a pratical case and face the phases of the process and remerber that we can abstract to know the theorical part
- Highlighted (green): "Alternate location"
  My comment: e.g. smart working or offices in another site
- Highlighted (yellow): "Continuous operation"
  My comment: i give some processes to do to other sites
- Highlighted (pink): "Repurpose of an area"
  My comment: you stop activities with a long RTO to free space for those with a short RTO

## Slide 35

- Highlighted (green): "Restore"
  My comment: from the backup: RPO = age of the backup
- Highlighted (yellow): "Replicate"
  My comment: database is down i have a replica can work
- Highlighted (pink): "Recreate"
  My comment: rebuild from other sources, e.g. emails: slow, like the manual recovery of orders in Carware

## Slide 36

- Comment pinned at the top right: the other things can be unavailable is equipments, usually in this case some machinery are very expenses and not have a backup. i have to go to another site, other suplliers or also competitors. they try to rent something or buy a new equipment but can arrive in weeks or months
- Highlighted (yellow): "Use more suppliers for the same product/service more suppliers for the same product/service"
  My comment: dual sourcing (doppio fornitore)
- Highlighted (green): "Replace"
  My comment: if we don't have the backup suppliers the restore phase can be very long, like months
- Highlighted (green): "Increase stock levels"
  My comment: stocks (scorte), e.g. solutions 2a-2c of Carware

## Slide 37

- Comment pinned at the top: can happen, the top management can tell you to do nothing, usually because the solution is so expensive or the recovery solution can be implemented in months
- Highlighted (green): "Record the rational for choosing to take Record the rational for choosing to take no action ng to take no action"
  My comment: but you must write it down with the reason: it is a conscious risk acceptance

## Slide 38

- Comment pinned at the top right: try to link the threat to the actors involved, i collect all the information  and then try to obtain top management pass
- Highlighted (yellow): "Mitigation measures should be developed to reduce the likelihoo Mitigation measures should be developed to reduce the likelihood or impact of unacceptable risks that developed to reduce the likelihoo impact of unacceptable risks that could disrupt the organisation. impact of unacceptable risks th could disrupt the organisation."
- Highlighted (pink): "Present the results to Top management for obtaining the approval or taking the decision to accept the risk Present the results to Top management for obtaining the approval or taking the decision to accept the risk"
- Highlighted (green): "the with To develop and implement them, the BC manager should work closely with risk, security, and IT security BC manager should work close risk, security, and IT security managers. risk, securi managers."
  My comment: BCM is not alone: the mitigations are often security controls owned by others

## Slide 39

- Comment pinned at the top: review the bia every one or two years
- Highlighted (yellow): "The BCP outlines the procedures an organ The BCP outlines the procedures an organisation has to implement to continu procedures an organisation has to implement to continue the business operations in has to implement to contin the business operations in the event of a disruption. the business operations in the event of a disruption."
  My comment: the BCP is the output of everything: you see it in module 3

## Slide 40

- Highlighted (yellow): "Disaster Recovery"
  My comment: started from it sector, business continuity is not always disaster recovery, because this is only restore of data of system when there is the disaster
- Highlighted (yellow): "Ensure ongoing operations during and after a disruption (improving the Ensure ongoing operations durin after a disruption (improving the company resilience). after a disruption (im company resilience)."
  My comment: BC keeps the whole business going (people, sites, suppliers, technology) against any threat; DR (Disaster Recovery) only restores IT and data. DR is one piece of BC: e.g. the technology recovery plan of module 3 is a DR plan inside the BCMS
- Highlighted (pink): "All the necessary business functions"
- Highlighted (green): "IT systems and critical data."

## Slide 41

- Highlighted (yellow): "Performing regular vulnerability assessments, penetration tests, exercises and simulations. Performing simulations."
  My comment: penetration test (test di intrusione): ethical hackers attack your systems to find weak points before the criminals do
- Highlighted (green): "Testing incident response plans, including proactive communication strategies with both internal and external stakeholders. Testing incident response plans, including with both internal and external stakeholders."
  My comment: this is what you do in the PoliMedical simulation of module 4
