# Otevrene otazky pred detailnim navrhem

## 1. Business a provozni model

1. Jaky presne typ energeticke soustavy je rizen: prenos, distribuce, vyrobni portfolio, nebo jejich kombinace?
2. Ktere zasahy musi byt mozne provest plne automaticky a ktere vzdy vyzaduji lidske schvaleni?
3. Jake jsou formalni provozni role, jejich pravomoci a eskalacni matice pri mimoradnem stavu?
4. Jak vypada rozhodovaci proces pri prepnuti ridici autority mezi lokalitami?
5. Jaka je tolerovana doba nedostupnosti jednotlivych business sluzeb v normalnim a krizovem rezimu?

## 2. Funkcni scope DRS

1. Ma DRS pouze operativni funkce SCADA/EMS, nebo i OMS/DMS, outage management, market interface nebo forecasting?
2. Je soucasti scope i podpora ostrovniho provozu, black-start, load shedding nebo special protection schemes?
3. Jak detailni ma byt podpora planovanych manipulaci, povolenkovych workflow a ctyroociho schvaleni?
4. Ma system poskytovat pouze doporuceni operatorovi, nebo i automaticky spoustet remedial actions?

## 3. Integrace a rozhrani

1. Ktere protokoly a standardy musi system podporovat: IEC 60870-5-104, IEC 61850, DNP3, OPC UA, CIM, jine?
2. Kolik externich systemu je potreba integrovat a jake jsou jejich trust boundaries?
3. Kde je system-of-record pro sitovy model, assety a planovana data?
4. Budou okolni systemy cist data pull mode, nebo je potreba event-driven integrace?
5. Existuje pozadavek na jednosmerne toky dat do reportingu nebo regulatornich systemu?

## 4. Data a kvalita dat

1. Jake objemy telemetrie, frekvence zmen a retention policy se ocekavaji?
2. Jak se bude resit kvalita dat, timestamp drift, chybna mapovani a stale values?
3. Jak casto se meni sitovy model a kdo schvaluje jeho nasazeni?
4. Je vyzadovan replay provozu, operator training simulator nebo forenzni rekonstrukce udalosti?

## 5. Nefunkcni pozadavky

1. Jake jsou cilove hodnoty pro latenci alarmu, latenci povelu, RTO a RPO?
2. Jake jsou pozadovane SLA po vrstvach: ridici jadro, historian, reporting, integrace?
3. Jaka je minimalni a maximalni akceptovatelna degradace systemu pri ztrate lokality, uzlu nebo site?
4. Jak dlouho musi byt uchovavana auditni stopa, provozni logy a historicka data?

## 6. Bezpecnost a compliance

1. Podle kterych regulatornich, sektorovych nebo internich standardu bude system posuzovan?
2. Jaky je pozadovany model spravy identit, MFA, PAM a certifikatove autentizace?
3. Jak se bude provadet patch management a vulnerability management v OT prostredi?
4. Ktere zony musi byt fyzicky nebo logicky oddelene a kdo je jejich vlastnik?
5. Je potreba podpora forenzni retence, WORM ulozist nebo offline obnovy proti ransomwaru?

## 7. Infrastruktura a provoz

1. Kolik datovych center je skutecne k dispozici a jaka je mezi nimi latence?
2. Je v pozadovanych lokalitach mozna synchronni replikace, nebo pouze asynchronni?
3. Ktere komponenty mohou bezet virtualizovane a ktere musi byt dedikovane nebo vendor appliance?
4. Jak jsou reseny redundantni napajeci vetve, casova synchronizace a out-of-band sprava?
5. Jak casto se budou provadet DR testy a kdo je za ne odpovedny?

## 8. Implementace a roadmapa

1. Bude system budovan greenfield, nebo jako evoluce existujiciho DRS?
2. Ktere casti se budou porizovat jako produkt a ktere jako zakazkovy vyvoj nebo integrace?
3. Existuji omezeni na konkretni dodavatele, platformy nebo certifikace?
4. Jak bude probihat akceptace funkcni bezpecnosti, kyberbezpecnosti a provozni pripravenosti?
