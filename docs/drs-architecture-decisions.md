# Architektonicka rozhodnuti DRS

Tento dokument shrnuje hlavni high-level rozhodnuti pro energeticky dispecersky ridici system (DRS) provozovatele kriticke infrastruktury. Duvodem neni presny technologicky design, ale obhajitelna architektonicka logika mezi business potrebou, aplikacni podporou a infrastrukturni odolnosti.

## 1. Ridici jadro je oddeleno od podpurnych a analytickych funkci

Prvni zasadni rozhodnuti je oddelit real-time ridici jadro od vseho, co neni nutne pro okamzite rizeni soustavy. Do ridiciho jadra patri sber telemetrie, zpracovani stavu site, alarm management, ridici povely a schvalene automaticke regulace. Reporting, dlouhodoba analytika, rozsahle dotazy a integrace do mene kritickych systemu jsou presunuty mimo tuto cestu.

Duvod je jednoduchy: kriticka infrastruktura nesmi byt ohrozena tim, ze nekdo spusti narocny report nebo ze externi integrace zahlti stejnou platformu, ktera zpracovava alarmy a povely. Oddelenim vrstev se zlepsuje determinismus, vykon i bezpecnost.

## 2. Povely maji jedinou autoritu, i kdyz data tecou do vice lokalit

DRS je navrzen jako dvoulokalitni system s aktivni a hot-standby lokalitou. Telemetrie muze byt prijimana v obou lokalitach soubezne, aby byla zalozni lokalita stale pripravena prevzit provoz. Naproti tomu pravo vydavat ridici povely musi mit v jednom okamziku pouze jedna autorita.

To je vedome rozhodnuti proti plne multi-master aktivni-aktivni architekture. U bezneho enterprise systemu je multi-master casto prijatelny, ale u ridiciho systemu kriticke infrastruktury by vyrazne zvedl riziko konfliktu povelu, split-brain scenaru a nejednoznacne odpovednosti. Konzervativnejsi model s jedinou autoritou je bezpecnejsi a provozne lepe obhajitelny.

## 3. Spoluprace cloveka a automatiky je rizena rezimy

Dispecer a automaticke funkce nesmi byt v logickem konfliktu. Proto je vhodne modelovat tri rezimy spoluprace: manualni rizeni, supervidovana automatika a plne predem autorizovana ochranna nebo regulacni reakce. Automatika smi zasahovat pouze v presne vymezenych situacich a s jasne definovanou auditni stopou.

Toto rozhodnuti zohlednuje realitu energetickeho provozu. Ciste manualni provoz by neobstal pri rychlych odchylkach, ciste autonomni provoz by naopak nebyl dostatecne transparentni pro slozite nebo krizove situace. Rezimy umoznuji spojit rychlost automatiky s odpovednosti lidskeho operatora.

## 4. Data jsou rozdelena do tri trid: real-time, historicka, konfiguracni

Navrh rozlisuje tri odlisne datove domeny:

- real-time provozni data
- historicka data
- konfiguracni data

Kazda z nich ma jiny zivotni cyklus, jinou pozadovanou latenci a jiny rizikovy profil. Real-time data musi byt zpracovana s minimalni latenci a kontrolou kvality. Historicka data musi byt bohata, dlouhodobe drzitelná a snadno analyzovatelna. Konfiguracni data musi byt verzovana, schvalovana a konzistentni napric aplikacemi.

Toto rozdeleni snizuje riziko, ze zmena v jedne datove domene nepozorovane destabilizuje jinou. Soucasne umoznuje nastavit odlisne technologie, retence a kontrolni mechanismy bez kompromisu v ridici vrstve.

## 5. Bezpecnost neni doplnek, ale strukturacni princip

DRS je system kriticke infrastruktury, a proto je bezpecnost navrhovana jako primarni architektonicke omezeni. To se promita do zonace OT/IT, dedikovane integracni DMZ, oddelene management site, silne autentizace, spravy privilegovanych pristupu, certifikatove identity systemu a centralni auditni stopy.

Architektonicky je podstatne, ze okolni systemy nekomunikuji primo do povelove cesty a ze servisni pristupy nejsou reseny ad hoc. Tato pravidla snizuji attack surface a usnadnuji regulatorni i forenzni obhajobu systemu.

## 6. Odolnost nevznika jen redundanci, ale i provoznim modelem

Redundantni servery, sitove prvky a uloziste jsou nutne, ale nestaci. Soucasti architektury musi byt take provozni runbooky, pravidelne testy failover, obnova ze zaloh, simulace ztraty uzlu i lokality a kontrola kvality casove synchronizace. Bez techto provoznich disciplin se deklarovana vysoka dostupnost v krizi casto nepotvrdi.

Proto je v navrhu explicitne zavedeno oddelene testovaci prostredi, hot-standby lokalita a pravidelne DR cviceni. Stejne dulezita jako samotna technologie je i schopnost organizace system bezpecne provozovat a menit.

## 7. Konfigurace a audit jsou first-class capability

U DRS neni konfigurace jen technicky detail. Sitovy model, adresace, mapovani telemetrie, pravidla automatiky nebo opravnene role primo ovlivnuji, jak system rozhoduje a co je schopen bezpecne ovladat. Proto je konfiguracni repozitar samostatnou architektonickou komponentou s verzovanim, schvalovacim workflow a kontrolami konzistence.

Stejne tak auditni stopa neni vedlejsi log. Musi zachytit, kdo, kdy, proc a s jakym vysledkem provedl zmenu nebo vydal povel. To je kriticke jak pro bezpecnost a compliance, tak pro post-incident analyzu.

## Shrnuti

Navrhovana architektura je zalozena na konzervativnim a obhajitelnem principu: kriticke ridici funkce musi byt jednoduche, deterministicke, oddelene a auditovatelne. Business potreba bezpecneho 24/7 provozu je tak prelozena do aplikacniho modelu s jasnou povelovou autoritou a dale do infrastruktury se segmentaci, redundanci a testovanou odolnosti. Detailni design by ted mel kvantifikovat NFR, presne rozhrani a provozni scenare failover, obnovy a krizoveho rizeni.
