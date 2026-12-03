# My annotations on 18_SLIDES_TRG_Cyber_CIR Introduction_2026.pdf

Highlights and comments I made on the slides of 18_SLIDES_TRG_Cyber_CIR Introduction_2026.pdf, slide by slide (Slide N = page N of the PDF). These are my own annotations: the comments are what the professor said in class or my doubts, so they count like my class notes; the slides stay the source of truth.

(Written by Studio from the annotations file next to the PDF. Regenerated on every change: do not edit.)

## Slide 3

- Highlighted (yellow): "Impacted heavily the other infrastructures located in the tunnel Impacted heavily the located in the tunnel"
  My comment: example of geographical interdependency (slide 23): same tunnel (galleria), many infrastructures hit together

## Slide 4

- Highlighted (yellow): "Triggered by the failure of a power line at the Lukmanier pass in central Switzerland; Triggered by the failure of a power line a Lukmanier pass in central Switzerland;"
  My comment: one fault in Switzerland switches off almost all of Italy: cross-border cascading effect (effetto a cascata)
- Highlighted (green): "Up to 5 deaths due to the lack of lighting and cost an estimated 120 million Euros. Up to 5 deaths due to the lack estimated 120 million Euros."
  My comment: numbers to remember: 9 hours, 5 deaths, 120 million

## Slide 5

- Highlighted (yellow): "Spread by hackers on the 13 of May 2017 and infected more than 200,000 computers in 150 countries; infected m countries;"
  My comment: WannaCry 2017: 200,000 pcs, 150 countries, ransom (riscatto) 300-600 $. among the victims the UK health service (NHS): an IT attack becomes a public health problem

## Slide 6

- Comment pinned at the top right: How to read this slide
  
  1. Left (WEF): how ready professionals feel for a serious attack on the critical infrastructures of their country, by region. In Europe and North America the share of 'not confident' is low but not zero.
  2. Top (Proofpoint): the most cited threats are insider threat (31%), DDoS (30%), email fraud (30%), cloud account compromise (30%), malware (29%), ransomware (28%).
  3. Bottom: half of the ransomware attacks of 2025 hit critical sectors.
  
  So: critical infrastructures are a main target, not a side one.

## Slide 7

- Highlighted (yellow): "Coordinated, harmful activities carried out with malign intent – to destabilize a target while staying below the threshold of formally declared war Coordinated, harmful activities carried out with malig staying below the threshold of formally declared war"
  My comment: below the threshold (soglia) of war: the attacker hurts you, but never enough to justify a military answer, so it is hard to react and hard to say who did it (attribuzione)
- Highlighted (green): "Combines conventional, unconventional, military and non-military means"
  My comment: e.g. a cyberattack on the power grid + fake news about the blackout at the same time: each piece alone looks small, together they destabilize (destabilizzano)
- Highlighted (yellow): "Can be coordinated and synchronized and deliberately target states’ and institutions’ vulnerabilities Can be coordin vulnerabilities"
  My comment: Why does a course on critical infrastructures talk about hybrid threats?
  
  Because CIs are the perfect target for them:
  1. they are interdependent (slide 22-23): hit one node and the cascade (effetto a cascata) does the rest of the work for the attacker;
  2. they are run by many owners, public and private (slide 11): nobody has the full picture, so a coordinated attack on several sectors is seen late;
  3. the damage falls on citizens (no power, no transport), which is exactly the pressure a hybrid attacker wants, without declaring war.
  
  Example: undersea cables (cavi sottomarini) and pipelines damaged in the Baltic Sea, plus GPS jamming (disturbo del segnale) in the same area: each event is 'only' an incident, together they test how ready the countries are.
  
  So: hybrid threats are one reason why the EU moved from terrorism only to all-hazards and cyber/hybrid threats (timeline on slide 19, CER and NIS2).
- Highlighted (green): "da, Deepfakes, Cyberattacks, Proxy Warfare, Ec Energy Supply Disruption, Satellite jamming, ychological Warfare… Pressure, Political Subversio Unauthorized drone flights,"
  My comment: the examples that touch CIs directly: energy, satellites (navigation and communications), drones over airports and power plants. e.g. in 2025 drone sightings closed airports like Copenhagen and Munich for hours

## Slide 8

- Highlighted (yellow): "Access to restricted or sensitive information/knowledge which can be misused by individuals or groups involved in criminal or terrorist activ Access to restricted or sensitive information/knowledge which can be misused by individuals or groups involved in criminal or terrorist activities"
  My comment: dual use (duplice uso): the same LLM that helps the student helps who prepares an attack

## Slide 9

- Highlighted (yellow): "Multiple attacks against LLMs have been developed"
  My comment: jailbreak: get around the filters of the model, e.g. ArtPrompt uses ASCII art to hide the forbidden word
- Highlighted (green): "Code development (cyber attacks)"
  My comment: the model writes malware or exploits for people who could not write them alone

## Slide 10

- Comment pinned at the top right: How to read this picture
  
  1. Left, power infrastructure: generation (central generating station, wind, CHP, fuel cells, solar panels on the houses), the step-up transformer (trasformatore elevatore), transmission lines (linee di trasmissione), substations (sottostazioni), down to residential, commercial and industrial users.
  2. Information infrastructure: the power system operator and the control center watch and drive the grid through data links; the data concentrator collects the data of the houses. The red arrows are these information flows.
  3. So the grid needs the IT/telecom network to be controlled, and the telecom network needs power to work: dependency in both directions, that is an interdependency (interdipendenza) of the physical and cyber type (slide 23).
  4. Right, the two maps (Choi 2017): green = transmission lines that are NOT susceptible to cascading failures, orange = lines that are. The point of the article: a small set of lines causes most of the big cascades.
  
  So: interdependency is not only between sectors, it is already inside one infrastructure (power + its control system).
- Highlighted (yellow): "A tiny fraction of trum Choi, C. Q. (2017). What Causes Cascading Power Grid power lines cause most of cascading power failures."
  My comment: so protection can be targeted (mirata): find the few lines that start the cascades and protect them first, same idea as the critical nodes of the VNA (slide 43)

## Slide 11

- Highlighted (yellow): "Networked human-made systems that function in synergy to produce continuous services Networked human-m continuous services"
- Highlighted (green): "Highly (and growingly) interdependent, rapidly changing"
- Highlighted (pink): "No single owner/operator/regulator – operating environment based on different goals/logic/priorities No single owner/operator/regu different goals/logic/priorities"
  My comment: nobody controls the whole thing: this is why you need multi-actor governance (slide 50)

## Slide 12

- Comment pinned at the top right: How to read this diagram (Kroger 2008)
  
  Centre: the system of dependent infrastructures. Around it, the factors that make it more vulnerable:
  1. societal: open society that attracts attacks, public acceptance of risk, urbanisation;
  2. system-related: complexity and interconnection;
  3. technological: innovation, failures;
  4. natural: resources, extreme events;
  5. institutional: market liberalisation (liberalizzazione), regulation, policies like Kyoto, historical socio-economic structures.
  
  So: vulnerability does not come only from technology.

## Slide 13

- Highlighted (yellow): "Critical infrastructure is an asset or system which is essential for the maintenance of vital societal functio Critical infrastructure is an asset or system which is essential for the maintenance of vital societal functions. The damage to a critical infrastructure, its destruction or"
  My comment: EU definition (directive 2008/114/EC): critical = essential for vital functions of society, and its damage would have a significant impact on the safety and well-being (benessere) of citizens
- Highlighted (green): "Reducing the vulnerabilities of critical infrastructure and increasing their resilience is one of the major objectives of Reducing the vulnerabilities of critical infrastructure and increasing their resilience is one of the major objectives of the EU. An adequate level of protection must be ensured increasin the EU. A and the"

## Slide 14

- Highlighted (yellow): "Energy, Transport, Banking, Financial market infrastructures, Health, Drinkin Energy, Transport, Banking, Financial market infrastructures, Health, Drinking water, Wastewater, Digital infrastructure market infrastructures, Health, Drinking water, Wastewater, Digital infrastructure, Public administration, Space, and Food. water, Wastewater, Digital infrastructur Public administration, Space, and Food."
  My comment: the 11 sectors of the CER directive (2023). the old ECI directive of 2008 covered only energy and transport (slide 20)

## Slide 15

- Highlighted (yellow): "The ‘Criticality’ is mostly based on the impact or consequences of CI disruption"
- Highlighted (green): "Infrastructure with extensive interdependencies, with limited alternatives or substitutes"
  My comment: criterion that is not obvious: it is critical even if small, when it has no substitutes and everybody depends on it
- Highlighted (pink): "Shift from Critical Sectors (Assets) to Critical Services (Functions) Shift from Critical Sectors (Asse to Critical Services (Functions)"
  My comment: what counts is not the plant itself but the service it gives. it is the logic of the US National Critical Functions (slide 21)

## Slide 16

- Highlighted (yellow): "“Zero risk” is unachievable"
  My comment: unachievable (irraggiungibile): so you also need resilience, not only protection
- Highlighted (green): "prevent disruption of service to the public; absorb the consequences of any disruption"
  My comment: The capacities of resilience, with an example (power grid):
  1. prevent: maintenance, protection from attacks;
  2. absorb (assorbire): the grid holds when one line fails (redundancy);
  3. restore: back to normal service quickly;
  4. adapt: in the short term with improvised solutions, in the long term by changing the way it works;
  5. prepare: plans and exercises to do all this.
  So: prevention is only the first of five.
- Highlighted (yellow): "prevent disruption of service to the public; absorb the consequences of any disruption; restore (recover) quickly normal performan"
- Highlighted (green): "absorb the consequences of any disruption; restore (recover) quickly normal performance; adapt to unforeseen disruption scenarios (shor"
- Highlighted (yellow): "restore (recover) quickly normal performance; adapt to unforeseen disruption scenarios (short- erm) and different circumstances of operation • adapt to unforeseen disruption scenarios (shor term) and different circumstances of operation (long-term); term) and di (long-term); • prepare to f"
- Highlighted (green): "long-term); prepare to fulfil the above goals."

## Slide 17

- Highlighted (yellow): "Includes Risk Management, but also goes beyond"
  My comment: What is the difference between protection and resilience?
  
  - protection / risk management: identifies and assesses risks, protects the assets (component level), no time dimension, mostly technical aspects;
  - resilience: gets ready to absorb, recover and adapt, keeps the service going (system level), has the time dimension (before, during, after), includes organisational, economic and social aspects.
  
  The curve at the bottom: system performance over time. Before the event: plan. Then performance falls (absorb), goes up again (recover) and adapts (adapt). The area lost under the curve is the loss of resilience: you want it small, that is a short fall and a fast recovery.
  
  So: same logic as RTO and MTPD in BCM.
- Highlighted (green): "Is associated with system performance/functionality Is associated with system performance/functionality and accepted degradation performance degradation"
  My comment: accepted degradation (degrado accettato): you accept to work at reduced capacity, like the MBCO in BCM

## Slide 18

- Highlighted (yellow): "Technical resilience ability to resist dama"
  My comment: physical: resist and repair
- Highlighted (green): "Organizational resilience including the processes o"
  My comment: processes, training, leadership
- Highlighted (pink): "Societal resilience cope with CI contin"
  My comment: citizens and groups that cope with the outage (disservizio)
- Highlighted (blue): "Economic resilience events."
  My comment: reduce economic losses

## Slide 19

- Comment pinned at the top right: EU timeline, how to read it
  
  1. Focus on terrorism: COM 2004, EPCIP 2006, ECI directive 2008.
  2. All-hazards (tutti i rischi): revised EPCIP 2013.
  3. Cyber and hybrid threats: NIS directive 2016, framework on hybrid threats 2016, cyber strategy 2020.
  4. Continuity of essential services and cross-border resilience: CER and NIS2 in 2023, and global supply chains (strategic dependencies 2021).
  
  NIS = Network and Information Systems, CER = Critical Entities Resilience. Lecture 20 of 3 december (Lazari) is on NIS and NIS2.

## Slide 20

- Highlighted (yellow): "Applies only to the energy and transport sectors"
  My comment: ECI 2008
- Highlighted (yellow): "Focuses solely on protective measures"
  My comment: only protection, no resilience
- Highlighted (green): "A much wider sectoral scope, covering eleven sectors"
  My comment: CER 2023
- Highlighted (green): "Provides a procedure for MS to identify critical entities using common criteria on the basis of a national risk assessment Provides a procedure for MS to identify the basis of a national risk assessment"
  My comment: MS = Member States (stati membri)

## Slide 21

- Highlighted (yellow): "vate sector in the country Connections, Distribution, Management and Supplies"
  My comment: the four categories of the US NCF: connect, distribute, manage, supply

## Slide 22

- Highlighted (yellow): "Interdependency is a linkage or connection Interdependency is a linkage or connection between two linkage or con between two infrastructure between two infrastructures where the state of each infrastructur infrastructures where the state of each infrastructure influences another state of each infras influences another"
  My comment: dependency vs interdependency: dependency = A depends on B (the phone network depends on power), one way only. interdependency = dependency in both ways (power also depends on telecoms for SCADA remote control). interdependency loops are the ones that amplify cascades

## Slide 23

- Highlighted (yellow): "Physical: of the exc"
  My comment: exchange of matter or energy: the power plant needs gas
- Highlighted (green): "Geographical: because of geo"
  My comment: closeness: pipes and cables in the same tunnel (Baltimore)
- Highlighted (pink): "Cyber: they ex"
  My comment: exchange of information: the SCADA of the power grid runs over the telecom network
- Highlighted (blue): "Logical: the state"
  My comment: none of the above: rules, policies, markets, e.g. a regulatory block

## Slide 24

- Highlighted (yellow): "System dependencies lead to impacts propagating to other systems, and;"
- Highlighted (green): "The combined impacts of the propagated event are of greater consequences than the root impacts, and; The combined impact the root impacts, and;"
  My comment: key condition: the propagated effect is worse than the first impact
- Highlighted (pink): "Multiple stakeholders and/or responders are involved"

## Slide 25

- Highlighted (yellow): "propagation of effects from one system to another were identified 428 times propagation of effects from one sy another were identified 428 times"
  My comment: 40 events analysed, 428 propagations: about 10 for each event
- Highlighted (green): "about half of these are from an initiating event to a first order impacts and the res about half of these are from a event to a first order impacts cascading effects of different"
  My comment: the other half goes further, to second and third order

## Slide 26

- Highlighted (yellow): "many systems are impacted more or less instantaneously (e.g. Food supply, Sewage many systems are impacted more or less instantaneously (e.g. Food supply, Sewage and Health care) instantaneou Health care)"
- Highlighted (green): "delays up to several days (Water supply, Road transportations and Agriculture) - gives the delays up to several days (Water supply, Roa transportations and Agriculture) - gives the opportunity for taking mitigating actions transportations and Agriculture) - gives th opportunity for taking mitigating actions"
  My comment: where there is a delay there is time to act: that is where plans are needed

## Slide 27

- Highlighted (yellow): "The most frequent mitigating condition category is coping capacity The most frequent mitigatin category is coping capacity"
  My comment: coping capacity (capacità di far fronte) = resources to take the hit: buffers, stocks, external resources, plans
- Highlighted (green): "Operational state below normal capacity"
  My comment: aggravating factor (aggravante): the system was already in trouble before the event
- Highlighted (pink): "Intentional events (hazards)"
  My comment: attacks make it worse: the attacker picks the worst moment

## Slide 28

- Comment pinned at the top right: How to read the table (Ouyang 2014)
  
  Rows: the ways to model interdependent infrastructures: empirical, agent-based, system dynamics, economic theory (input-output, CGE), network-based (topology, flow), others.
  Columns: how much input data they need and how easy it is to get, which interdependencies they cover (P physical, C cyber, G geographical, L logical), computational cost, maturity.
  
  Note: input-output (IIM) needs little, accessible data but covers only P and C.
  So: that trade-off explains why it is used so much.

## Slide 29

- Highlighted (yellow): "Leontief’s I-O model presents a framework capable of describing the degree of interconnectedness among various economic Leontief’s I-O model presents a framework capable of descri the degree of interconnectedness among various economic sectors the deg sectors"
  My comment: the formula x = Ax + c in words: total output of each sector = what I sell to the other sectors for their production + what I sell to final demand. aij = how much input from sector i is needed to make one unit of sector j

## Slide 30

- Highlighted (yellow): "Assumption - the level of economic dependency is the same as the level of physical dependency Assumption - the level of econom the level of physical dependency"
  My comment: the strong assumption: if I buy 20% of my inputs from energy, I depend physically 20% on energy. not always true

## Slide 31

- Comment pinned at the top right: IIM (Inoperability Input-Output Model) with a numerical example
  
  Formula: q = A* q + c*. The inoperability of each sector = what comes from the others (A* q) + what the attack causes directly (c*). Solution: q = (I - A*)^-1 c*.
  
  Two sectors: energy (1) and telecoms (2). A*: telecoms depend 0.5 on energy, energy depends 0.2 on telecoms. Attack: c* = (0.3 ; 0), that is 30% direct inoperability on energy.
  q1 = 0.2 q2 + 0.3 and q2 = 0.5 q1 -> q1 = 0.1 q1 + 0.3 -> q1 = 0.3 / 0.9 = 0.333; q2 = 0.167.
  
  Reading: energy ends at 33% inoperability (more than the first 30%, because of the feedback (ritorno) from telecoms), and telecoms at 17% even if nobody attacked them.
  Hypothetical values, only to see the mechanism. Inoperability = number between 0 (all works) and 1 (stopped), slide 32.

## Slide 32

- Highlighted (yellow): "Inoperability is defined as the inability of the system to perform its intended natural or engineered functions Inoperability is defined engineered functions"
- Highlighted (green): "Inoperability is assumed to be a continuous variable evaluated between 0 and 1"
  My comment: 0 = works normally, 1 = completely stopped, 0.3 = 30% of the function lost
- Highlighted (pink): "The physical-based (or supply-based) model propagates inoperability in terms of degraded capacity to deliver the intended outputs The physical-based (or supply-based) m capacity to deliver the intended outputs"
  My comment: supply-based: forward propagation, the supplier stops and the customers are left without
- Highlighted (blue): "The demand-based model propagates inoperability as the reduced production resulting from perturbations to the demand The demand-based model propaga from perturbations to the demand"
  My comment: demand-based: backward propagation, the customers stop buying and the suppliers produce less

## Slide 33

- Comment pinned at the top right: How to read the chart (Katrina, Louisiana)
  
  x = thousands of employees in the sector, y = economic loss per employee (log scale, scala logaritmica).
  1. Top left: small sectors with very high direct losses (refining, utilities, oil & gas).
  2. Bottom right: big sectors with mostly indirect losses, arrived by propagation (services, trade).
  
  So: without an interdependency model you would only see the direct damage.

## Slide 34

- Comment pinned at the top right: Same chart after the lessons of Katrina: with preparedness measures the point of trade (wholesale & retail, circled) goes down, so the indirect losses get smaller.
  So: the IIM also tells you how much it is worth investing in preparedness.

## Slide 35

- Comment pinned at the top right: How to read the chart (Setola 2007)
  
  The availability of the IP connection is cut by 10% and you look at the inoperability of the hospital services over the iterations of the model.
  1. Traditional hospital: almost all services stay under a few percentage points.
  2. Modern hospital (all networked): many services go up to 10-12%.
  
  So: the more you digitalise, the more the cyber dependency becomes a continuity risk.

## Slide 36

- Highlighted (yellow): "Direct cost to the firm (green) The total upstream costs to su"
  My comment: same chart as lecture 1 (Class 1-2 slides, slide 7): the direct cost is a small part, almost everything is downstream (a valle)
- Highlighted (green): "The total upstream costs to sup Total downstream costs (gray)"

## Slide 37

- Highlighted (yellow): "Estimated $250 and $300 million in lost revenue due to the incident Estimated $250 and $300 m revenue due to the incident"
  My comment: NotPetya 2017 on Maersk (container shipping): 250-300 million of lost revenue for the company, but the table below estimates the total downstream costs on the economy in the order of tens of billions of $ (about 17-20 billion, depending on the resilience measure Mi)

## Slide 38

- Highlighted (yellow): "Vulnerable nodes - susceptible to threats which can affect the node functionality (the service they provide); Vulnerable nodes - su service they provide);"
- Highlighted (green): "Propagation of inoperability and demand variations throughout nodes within and between (inter)dependent CIs. Propagation of inoperability an between (inter)dependent CIs."
  My comment: DMCI (Dynamic Functional Modelling of vulnerability and Interdependency of CIs) = a POLIMI model that simulates over time how the loss of service spreads between nodes

## Slide 39

- Comment pinned at the top right: How to read the DMCI diagram
  
  1. Inputs: external threats, service demand, network features.
  2. Threats cause a threat impact on the node (loss of functional integrity).
  3. Interdependencies (proximity, internal and external functional, logical) spread inoperability and move the demand (demand balancing and shift).
  4. The effect is the service degradation, compared with the real demand: the difference is the service loss.
  5. Output: the performance of the system.

## Slide 40

- Highlighted (yellow): "Quantifies how threats impact the node’s service capacity Quantifies how threats node’s service capacity"
  My comment: functional integrity F: goes down when the threat hits the node, then goes back up
- Highlighted (green): "Quantifies how disturbances coming from other CI networks reduce the maximum service level of a Quantifies how disturbances coming from other C networks reduce the maximum service level of a node netw node"
  My comment: inoperability I: the part that comes from the other nodes
- Highlighted (pink): "Service loss"
  My comment: service loss = demand - service delivered: it is the final indicator

## Slide 41

- Highlighted (yellow): "322 Transportation nodes in Italy 3 Airports"
  My comment: the real network of the SICt case: every road, railway, airport and metro piece is a node of the DMCI model
- Highlighted (green): "7 Metr 10 Customs 122 Transpo"
  My comment: customs (dogane) = the border points between Italy and Switzerland, where the two networks meet

## Slide 42

- Highlighted (yellow): "The PPC in Lombardy involves operators in the transportation sector"
  My comment: the operators give the data: without them you cannot build the model. the slide does not say what PPC stands for, ask in class
- Highlighted (green): "Data: Infrastructure type, name, geo-localisation, physical and functional characteristics, interdipendencies with other nodes and other infrastructures (es. energy, telecommunications), service type and capacity, standard service demand (including seasonality)..."
  My comment: the hardest data to collect, and the most important for cascades

## Slide 43

- Highlighted (yellow): "Critical nodes have the property to influence and degrade the service Critical nodes have the property to influence and degrade the service capacity of other nodes and the influence and degrade the servi capacity of other nodes and the infrastructure system as a whol capacity of other nodes and the infrastructure system as a whole"
  My comment: critical = if it falls, the others fall (trigger)
- Highlighted (green): "Sensible nodes are susceptible to being disrupted by disturbances of other Sensible nodes are susceptible to b disrupted by disturbances of other nodes in the system. They are disrupted by disturba nodes in the system. dependent on the fun"
  My comment: sensible = it falls if the others fall (target)
- Highlighted (pink): "VNA is conducted through simulation campaigns in which each experiment assumes the total loss of functional integrity of one of the mapped nodes VNA is conducted through simulation campaigns in which each experim assumes the total loss of functional integrity of one of the mapped nodes"
  My comment: VNA = Vital Node Analysis: switch off one node at a time and look at what happens

## Slide 44

- Highlighted (yellow): "Probabilities for specific hazards and threats"
  My comment: integrated risk = exposure to threats x vulnerability of the node x simulated consequences

## Slide 45

- Comment pinned at the top right: Real scenario: the snowfall (nevicata) of 21-23 december 2009 in Lombardy.
  The chart on the right: the performance of a node falls to zero (vulnerability), stays down for the response time, then goes back up (resourcefulness, capacità di reagire).
  So: by changing the parameters you test protection and response strategies.

## Slide 46

- Highlighted (yellow): "whose disruption would cause a enefit the most from coordinated Involving transportation nodes in the border area whose disruption would cause a significant impact in both countries, and might benefit the most from coordinated cross-border emergency management significant impact in both countries, an cross-border emergency management"
  My comment: scenarios chosen on purpose at the border, where nobody alone has the full picture
- Highlighted (green): "Scenario 1 – Heavy Snowfall"
  My comment: the one of slide 45 (Lombardy, december 2009)

## Slide 47

- Highlighted (yellow): "Evaluation of possible collaborative protection and resilience strategies by varying simulation parameters Evaluation of possible c simulation parameters"
  My comment: the model is a lab (laboratorio): you change e.g. the response time and see the effect, results on slide 48
- Highlighted (green): "Map existing information flows and find gaps"
  My comment: who calls whom in an emergency: often the gaps are here, not in the technology

## Slide 48

- Highlighted (yellow): "up to 11% impact reduction at system level, but with early saturation effect"
  My comment: reducing response times helps up to a point, then saturation: beyond that it is not worth investing
- Highlighted (green): "oiting replaceable services (roads vs railways substitution) Local reductions in disservice: 22% in roads and highways; 60% at Malpensa"
  My comment: using substitute services (road instead of railway) cuts the local outage a lot

## Slide 49

- Highlighted (yellow): "Shared rules (Agreements, Guidelines, documents) valid at cross-border level to harmonize the organizational and Shared rules (Agreements, Guidelines, documents) valid cross-border level to harmonize the organizational and operational emergency response models cross-border level to harmonize the organ operational emergency response models"
  My comment: first outcome is organisational, not technical: same rules on both sides of the border
- Highlighted (green): "An IT platform for an effective monitoring, information sharing and operational coordination in critical situatio An IT platform for an effective monitoring, information sharing and operational coordination in critical situations location of resources, vehicles and assets, webcam contents"
  My comment: the PIC platform asked for in slide 47

## Slide 50

- Highlighted (yellow): "Creating a multi-sector governance structure"
  My comment: because no single owner controls the system (slide 11)
- Highlighted (green): "Establishing trust between government and operators by securing information sharing Establishing trust between gover by securing information sharing"
  My comment: without trust operators don't share data on their vulnerabilities: same barrier seen in CERTFin (module 4)
- Highlighted (pink): "Cross-border collaboration and policies alignment, to address transboundary interdependencies Cross-border collaboration and policies alig address transboundary interdependencies"
  My comment: e.g. the Italy-Switzerland blackout of 2003, the SICt project
