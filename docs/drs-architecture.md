# High-level architektura DRS

Soubor shrnuje high-level navrh energetickeho dispecerskeho ridiciho systemu (DRS) pro provozovatele kriticke infrastruktury. Model je strukturovan podle ArchiMate 3.2 vrstev a je zamerne bez vazby na konkretni vendor produkty.

Pozn.: importovatelny ArchiMate model v CSV a XML byl zjednodusen do prezentacni varianty. Detailni prvky byly agregovany do mensiho poctu business sluzeb, aplikacnich bloku, datovych objektu a technologickych platforem, aby byl model citelnejsi pri obhajobe a prezentaci. Text nize zustava detailnejsi referencni interpretaci.

Souvisejici vystupy:

- Architektonicky prehled: `docs/drs-architecture-overview.svg`
- Open Exchange XML pro Archi: `docs/drs-archimate-exchange.xml`
- ArchiMate inventura elementu: `docs/drs-archimate-elements.csv`
- ArchiMate inventura vztahu: `docs/drs-archimate-relations.csv`
- Strucna rozhodnuti: `docs/drs-architecture-decisions.md`
- Otevrene otazky: `docs/drs-open-questions.md`

## 1. Rozsah a predpoklady

- DRS ridi provoz energeticke soustavy v rezimu 24/7.
- Nasazeni je on-premise ve dvou vlastnich datovych centrech.
- Pozadovany je vysoky duraz na dostupnost, bezpecnost, auditovatelnost a odolnost proti kybernetickym i provoznim incidentum.
- System se integruje na mereni, planovani, analyzy a reporting, ale ridici jadro zustava oddeleno od mene kritickych zpracovani.
- Pro priklad je uvazovan model s jednim aktivnim ridicim stanovisem a jednim hot-standby stanovisem. Telemetrie muze tect do obou lokalit soubezne, prava k vydani ridicich povelu ma v jeden okamzik pouze aktivni lokalita.

## 2. Architektonicke pohledy

Pro prekresleni v Archi nebo Enterprise Architect doporucuji vytvorit minimalne tyto 4 view:

1. `Business Context View`
2. `Application Cooperation View`
3. `Data and Information View`
4. `Technology / Deployment View`

Soubor `drs-architecture-overview.svg` slouzi jako rychly exportni prehled. CSV soubory obsahuji inventuru elementu a vztahu pro snadne prekresleni do formalni ArchiMate notace.

## A. Business vrstva

### A1. Hlavni business akteri a role

| Element | Typ ArchiMate | Popis |
| --- | --- | --- |
| Provozovatel kriticke infrastruktury | Business Actor | Organizace odpovedna za bezpecny a spolehlivy provoz soustavy. |
| Smenovy dispecer | Business Role | Operativne ridi sit, potvrzuje nebo vydava povely, sleduje alarmy a stav soustavy. |
| Vedouci smeny | Business Role | Prebira eskalace, schvaluje vybrane zasahy a koordinuje provoz pri vyssim stupni zavaznosti. |
| Koordinator mimoradnych stavu | Business Role | Ridici role pro blackout, poruchu prvku, ostrovni provoz nebo jine krizove situace. |
| Terenni obsluha | Business Role | Provede fyzicke zasahy v technologii a potvrzuje stavy v terenu. |
| Externi provozni partneri | Business Actor | Okolni dispecinky, provozovatele prenosove/distribucni soustavy, pripadne regulatorni a krizove autority. |

### A1. Klicove business sluzby

| Business sluzba | Hodnota pro provoz |
| --- | --- |
| Dispecerske rizeni v realnem case | Bezpecne a plynule rizeni soustavy v beznem provozu. |
| Rizeni alarmu a mimoradnych stavu | Vcasna detekce, eskalace a koordinace reakce na abnormality. |
| Podpora planovanych manipulaci a odstatek | Bezpecne provedeni planovanych zasahu do site a zarizeni. |
| Vyhodnoceni bezpecnosti provozu | Overeni limitu, N-1 pripravnosti a provozni stability. |
| Provozni reporting a audit | Zpetna dohledatelnost zasahu, souladu a vykonu provozu. |

### A1. Hlavni business funkce a procesy

| Funkce / proces | Hlavni role | Strucny popis |
| --- | --- | --- |
| Monitorovani stavu soustavy | Smenovy dispecer | Sledovani napeti, vykonu, stavu prvku, odchylek a kvality telemetrie. |
| Vyhodnoceni limitu a odchylek | Smenovy dispecer, Vedouci smeny | Posouzeni, zda je provoz v bezpecnem stavu a zda je nutny zasah. |
| Vydani a potvrzeni ridicich povelu | Smenovy dispecer | Bezpecne zadani, autorizace, prenos a potvrzeni ridiciho prikazu. |
| Automaticka regulace a ochranne zasahy | Automatizovana business schopnost | Rychle preddefinovane reakce v mezich schvalenych pravidel. |
| Rizeni mimoradnych stavu | Koordinator mimoradnych stavu | Eskalace, rozhodovani, koordinace internich a externich stran. |
| Koordinace manipulaci a odstatek | Smenovy dispecer, Terenni obsluha | Rizene provedeni planovanych prepinani, blokaci a obnov. |
| Provozni vyhodnoceni a reporting | Vedouci smeny, Externi partneri | Provozni statistiky, auditni stopa, post-incident review. |

### A1. Spoluprace dispecera a automatickych funkci

Navrhovany provozni model:

- Automaticke funkce smi provadet jen predem povolene zasahy s jednoznacne definovanym rozsahem a hranicemi.
- Dispecer je primarni autorita pro nestandardni nebo kombinovane zasahy.
- System musi umet tri rezimy: `manual`, `supervised automation`, `automatic protection/regulation`.
- Kazdy automaticky zasah musi byt auditovan a zpetne dohledatelny stejne jako manualni povel.
- Pri ztrate duvery v data, poruse synchronizace nebo split-brain riziku se system prepina do konzervativnejsiho rezimu a omezi automaticke povelovani.

## B. Aplikacni a datova vrstva

### B1. Aplikacni architektura

#### Hlavni aplikacni komponenty

| Komponenta | Odpovednost | Vazba na business sluzby |
| --- | --- | --- |
| Dispecerske HMI | Vizualizace stavu soustavy, alarmu, topologie, manualni zasahy | Dispecerske rizeni, Rizeni alarmu |
| RT Telemetry Gateway | Sber telemetrie, stavu a udajovych toku z okolni technologie | Dispecerske rizeni |
| Topology and State Processor | Vypocet provozniho obrazu, topologie, kvality dat a odvozenych stavu | Dispecerske rizeni, Vyhodnoceni bezpecnosti |
| Alarm and Event Manager | Detekce alarmu, korelace udalosti, prioritizace, eskalace | Rizeni alarmu a mimoradnych stavu |
| Command Management | Validace, autorizace, vydani a potvrzeni ridicich povelu | Dispecerske rizeni |
| Automatic Control Engine | AGC/AVC, load shedding, remedial actions, ochranna logika | Dispecerske rizeni, Rizeni mimoradnych stavu |
| Contingency and Security Analysis | N-1 analyza, simulace dopadu, doporuceni operatorovi | Vyhodnoceni bezpecnosti provozu |
| Switching Workflow | Manipulacni postupy, odstavky, potvrzovani kroku a ctyrooci princip | Podpora planovanych manipulaci |
| Integration / API Hub | Integrace na planovani, analyzy, reporting a externi rozhrani | Vsechny ne-real-time integrace |
| Historian | Ukladani historickych casovych rad, replay, post-incident analyza | Reporting a audit |
| Configuration and Asset Repository | Sitovy model, konfigurace, asset metadata, baseline | Vsechny provozni funkce |
| Reporting and Analytics Mart | Katalog reportu, regulatorni vystupy, dashboardy | Provozni reporting a audit |
| IAM / PKI Adapter | Vazba na identity, role, certifikaty a autorizacni politiku | Bezpecny pristup a audit |
| Audit Log Service | Nemodifikovatelna auditni stopa povelu, zmen konfigurace a prihlaseni | Reporting a audit |

#### Navrh vazeb mezi aplikacemi

- `RT Telemetry Gateway` prijima provozni data z technologie a predava je do `Topology and State Processor`.
- `Topology and State Processor` publikuje aktualni stav do `Dispecerske HMI`, `Alarm and Event Manager`, `Automatic Control Engine` a `Contingency and Security Analysis`.
- `Command Management` je jedina aplikacni vstupni brana pro vsechny ridici povely smerem do technologie.
- `Automatic Control Engine` nevydava povely obchazenim procesu, ale vola `Command Management`.
- `Switching Workflow` ridi planovane kroky a muze vytvaret navrhy povelu, ktere znovu potvrzuje `Command Management`.
- `Historian` odklada vsechny schvalene provozni streamy z real-time vrstvy, aby nezatizoval ridici jadro dotazy z reportingu.
- `Integration / API Hub` je oddelena integracni vrstva pro okolni systemy a nema prime pravo zasahovat do real-time povelove cesty.

#### Vazba business sluzeb na aplikace

| Business sluzba | Klicove aplikace |
| --- | --- |
| Dispecerske rizeni v realnem case | Dispecerske HMI, RT Telemetry Gateway, Topology and State Processor, Command Management, Automatic Control Engine |
| Rizeni alarmu a mimoradnych stavu | Alarm and Event Manager, Contingency and Security Analysis, Dispecerske HMI, Audit Log Service |
| Podpora planovanych manipulaci a odstatek | Switching Workflow, Configuration and Asset Repository, Command Management |
| Vyhodnoceni bezpecnosti provozu | Topology and State Processor, Contingency and Security Analysis, Historian |
| Provozni reporting a audit | Historian, Reporting and Analytics Mart, Audit Log Service |

### B2. Datova architektura

#### Klicove datove objekty

| Datovy objekt | Zdroj pravdy | Primarni konzumenti | Trida dat |
| --- | --- | --- | --- |
| Real-time mereni | RT Telemetry Gateway | State Processor, HMI, Alarm Manager, Automatic Control | Real-time provozni data |
| Stav zarizeni | State Processor | HMI, Command Management, Contingency Analysis | Real-time provozni data |
| Sitovy model a topologie | Configuration and Asset Repository | State Processor, Workflow, Analysis | Konfiguracni data |
| Alarm / udalost | Alarm and Event Manager | HMI, Vedouci smeny, Audit, Reporting | Provozni udalosti |
| Ridici povel | Command Management | RT Gateway, Audit, Historian | Kriticka transakcni data |
| Manipulacni plan | Switching Workflow | HMI, Command Management, Terenni obsluha | Provozni / planovaci data |
| Bezpecnostni scenar / N-1 pripad | Contingency Analysis | Dispecer, Vedouci smeny | Analyticka data |
| Historicka casova rada | Historian | Reporting, Post-incident analyzy, Replay | Historicka data |
| Konfiguracni baseline | Configuration and Asset Repository | Vsechny core aplikace | Konfiguracni data |
| Auditni stopa | Audit Log Service | Audit, Security, Compliance, Forensics | Bezpecnostni data |

#### Datove principy

- Real-time a historical data jsou oddelena kvuli vykonu, determinismu a provozni bezpecnosti.
- Konfiguracni data maji verzovani, workflow schvaleni a kontrolu konzistence pred nasazenim do produkce.
- Ridici povel je samostatny auditovatelny objekt se stavovym cyklem `created -> validated -> authorized -> sent -> acknowledged -> closed`.
- Historian preuzima pouze replikovana nebo streamovana data z ridici vrstvy, nikdy necte prime provozni interni pametove struktury.
- Auditni stopa je nemodifikovatelna a casove synchronizovana napric aplikacemi.

## C. Technologicka / infrastrukturni vrstva

### C1. Logicke infrastrukturni zony

| Zona | Ucel | Typicke prvky |
| --- | --- | --- |
| Control Zone | Vlastni ridici jadro s nizkou latenci a vysokou dostupnosti | HMI, State Processor, Alarm Manager, Command Management, Automatic Control |
| Integration Zone / OT DMZ | Bezpecne napojeni na okolni OT/IT systemy a protokolove gatewaye | RT gateways, API hub, protokolove prevodniky, buffer servery |
| Data Zone | Historizace, reporting, analyzy a replay | Historian, Reporting Mart |
| Security and Management Zone | IAM, PKI, SIEM, monitoring, backup, patch repo, bastion host | IAM/AD/PKI, Monitoring, Audit, Backup |
| User Access Zone | Operaterske stanice a servisni pristupy | HMI workstations, jump host, privilegovany pristup |

### C2. Prostredi a rozmisteni

| Prostredi | Ucel | Charakteristika |
| --- | --- | --- |
| PROD DC-A | Aktivni ridici lokalita | Drzi kontrolni autoritu a primarni operatersky provoz |
| PROD DC-B | Hot-standby / DR lokalita | Prubezne synchronizovana, pripravena prevzit rizeni |
| TEST / UAT | Test zmen, integraci a scenaru | Fyzicky i sitove oddelena, bez primeho zasahu do produkce |

Pokud ma organizace pouze dve datova centra, sekundarni lokalita plni soucasne roli `hot standby production` i `disaster recovery`.

### C3. Fyzicka infrastruktura

| Prvek | Navrh |
| --- | --- |
| Servery | Redundantni x86 servery v kazde lokalite, N+1 dimenzovani pro ztratu jednoho hostu bez ztraty sluzby |
| Virtualizace | Cluster virtualizace pro vetsinu aplikacnich komponent; kriticke real-time gatewaye mohou byt dedikovane dle latency a vendor omezeni |
| Site | Dualni nezavisla sitova cesta, oddelene VLAN / security zones, redundantni core switche a firewally |
| Uloziste | Rychle sdilene uloziste pro core aplikace, oddelene uloziste pro Historian, immutable uloziste pro audit a zalohy |
| Casova synchronizace | Redundantni NTP/PTP s referencnim zdrojem a dohledem na drift |
| Pristup spravy | Bastion / jump host, MFA, PAM, oddelena management sit |
| Zaloha a obnova | Online replikace mezi lokalitami, pravidelne offline testy obnovy, oddelene medium proti ransomwaru |

### C4. Vazba aplikaci na infrastrukturu

| Aplikace | Primarni nasazeni | Poznamka k HA |
| --- | --- | --- |
| Dispecerske HMI | Control Zone, PROD DC-A + standby v DC-B | Operaterske stanice v aktivni i zalozni lokalite |
| RT Telemetry Gateway | Integration Zone v obou DC | Paralelni prijem dat, deterministicka kontrola aktivni instance |
| State Processor / Alarm / Command | Real-time app cluster v obou DC | Aktivni/standby s replikaci stavu a quorum logikou |
| Automatic Control Engine | Real-time app cluster | Pri failover musi respektovat provozni rezim a autorizaci |
| Historian | Data Zone v obou DC | Replikace a oddeleni od ridiciho vykonu |
| Configuration Repository | Control/Data Zone | Verzovani, schvaleni a konzistencni kontroly |
| Reporting Mart | Data Zone | Muze byt dostupne s mensi prioritou nez ridici jadro |
| IAM / PKI / Audit | Security and Management Zone | Nezavisle od business aplikaci, ale s HA a forenzni retenci |

### C5. Principy vysoke dostupnosti a odolnosti

- Jedna kontrolni autorita pro vydani povelu, aby nevznikl konflikt mezi lokalitami.
- Aktivni a hot-standby lokalita s pravidelne testovanym failover scenarem.
- Soubezny prijem telemetrie do obou lokalit, ale rizene povoleni povelove cesty jen v aktivni lokalite.
- N+1 infrastruktura na compute, storage, siti i napajeni.
- Oddeleni real-time datove drahy od reportingu a integraci.
- Nemodifikovatelna auditni stopa a bezpecnostni logy s centralni korelaci.
- Segmentace OT/IT, minimalni privilegia, PAM, MFA, certifikatova autentizace pro systemove integrace.
- Pravidelne DR cviceni, testy obnovy a simulace ztraty uzlu, lokality i komunikacniho segmentu.

## D. Architektonicka konzistence

### D1. Priklad vazby business potreba -> aplikace -> infrastruktura

Priklad: `rychle a auditovatelne reseni mimoradneho stavu`.

1. Business potreba: dispecer musi do sekund vyhodnotit abnormalitu, bezpecne rozhodnout a bud automaticky nebo manualne provest zasah.
2. Business sluzby: `Rizeni alarmu a mimoradnych stavu`, `Vyhodnoceni bezpecnosti provozu`, `Dispecerske rizeni v realnem case`.
3. Aplikace: `RT Telemetry Gateway` doda data, `Topology and State Processor` vypocte obraz site, `Alarm and Event Manager` vytvori priorizovany alarm, `Contingency and Security Analysis` doporuci zasah, `Command Management` zajisti autorizovany povel, `Audit Log Service` zapise stopu.
4. Infrastruktura: real-time app cluster v aktivni lokalite, redundantni OT sit, synchronizovany cas, HA uloziste a hot-standby lokalita pro prevzeti rizeni.

Bez konzistentni vazby techto tri vrstev nevznikne pozadovana schopnost systemu v realnem case bezpecne reagovat.

### D2. Hlavni architektonicka rizika

| Riziko | Dopad | Navrhovana mitigace |
| --- | --- | --- |
| Split-brain mezi lokalitami | Konfliktni povely do technologie | Jedna kontrolni autorita, quorum pravidla, manualni potvrzeni failover |
| Nekvalitni nebo opozdena telemetrie | Chybna rozhodnuti automatiky i operatora | Quality flags, stale-data detekce, degradovane provozni rezimy |
| Prilis tesna vazba reportingu na core | Ohrozeni latence ridiciho jadra | Historian a reporting oddelit od online povelove cesty |
| Slaba sprava konfigurace | Nekonzistentni model site a riziko spatnych povelu | Verzovani, schvaleni, simulace a deployment gates |
| Nedostatecna segmentace OT/IT | Zvysene kyberneticke riziko | Security zoning, DMZ, PAM, MFA, audit, certifikaty |
| Neotestovany DR failover | Selhani pri skutecne havarii | Pravidelna cviceni, runbooky, metriky RTO/RPO |

### D3. Dalsi krok v navrhu

- Kvantifikovat NFR: latence, RTO, RPO, maximalni ztrata dat, retence, dostupnost po vrstvach.
- Dodelat katalog rozhrani: protokoly, frekvence, trust boundaries, vlastnici integraci.
- Dodelat use-case detail pro `mimoradny stav`, `planovana manipulace` a `failover ridici lokality`.
- Rozdelit aplikace na build-vs-buy a identifikovat vendor nebo integracni zavislosti.
- Navrhnout provozni model zmen, patchingu, testovacich oken a kybernetickych kontrol.
