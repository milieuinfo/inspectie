# Use cases van de inspectie-applicatie

Dit werkdocument beschrijft de use cases van de nieuwe applicatie (DBS) voor de inspecteurs van het
departement Omgeving: van de aanleiding tot het afsluiten van het handhavingsdossier. De use cases
sluiten op elkaar aan: elke use case vertrekt van een **toestand** en eindigt in een of meer
toestanden, en een eindtoestand is de begintoestand van een volgende use case. Zo vormen ze één
keten, met vertakkingen en lussen.

Per use case staat de beschrijving in `src/main/input/ucNN-<naam>/usecase.md`. Het datavoorbeeld dat
later bij een use case hoort, komt in dezelfde map.

**Bronnen:** de userflows (To Be) in [`bronnen/userflows/`](bronnen/userflows/) (voorbereiding
controle, controle registreren, pv opmaken), de regelgeving in
[`bronnen/regelgeving/`](bronnen/regelgeving/README.md), de API-specificatie van het VHP in
[`bronnen/vhp/`](bronnen/vhp/README.md) met de [veldenlijst](bronnen/vhp/velden.md), de
[afstemming met het VHP](vhp-afstemming.md) en de beslissingen in het [beslisdocument](beslisdocument.md). Afgesproken met de business op 9/12/2026.

## Afspraken

| # | Afspraak |
|---|---|
| A1 | Eén use case is één **gebruikersdoel**: één actor, één zitting, één resultaat dat de volgende use case overneemt. De stappen uit de userflows vormen het hoofdscenario. |
| A2 | De use cases sluiten aan via **benoemde toestanden** (zie hieronder). |
| A3 | Scope: van de **aanleiding** tot het **afsluiten van het handhavingsdossier**, met bestuursdocumenten, maatregelen en de opvolging van actiepunten. Buiten scope: onmiddellijke inning, oude VCRO-dossiers van vóór 1/4/2026, het nabouwen van VHP-domein (handhavingsbeslissing, sanctiedossier, recidive), het gemeentelijk vergunningenregister. |
| A4 | Voorrang bij tegenstrijdigheid: **regelgeving > API van het VHP > beslissingen in het beslisdocument > userflows**. Een afwijking van een userflow staat in de use case. |
| A5 | **Context** per use case: *terrein* (alleen mobiel, bv. een bedrijfsbezoek), *kantoor*, *beide* of *systeem*. Wat op beide kan, werkt mobiel en op kantoor gelijk; alleen de standaardwaarden verschillen (tijd en locatie van het toestel). |
| A6 | **Systemen:** DBS is de nieuwe applicatie; **TOBE** is het externe systeem voor monstername en analyse (emissiepunten, analyseopdracht, resultaten, nu per mail); het **VHP** is het Vlaams Handhavingsplatform. |
| A7 | **Actoren:** toezichthouder 1 (TH1, de ingelogde inspecteur), toezichthouder 2 (TH2, eventueel extern), **handhavingsmanager (HHM)**, belanghebbende. Een toezichthouder kan ook **herstelinstantie** zijn (DABM, art. 16.1.3); of dat voor elke inspecteur van het departement geldt, en in welke rol de applicatie in het VHP registreert, is beslisdocument A14. |

## Actoren

| Actor | Rol in de use cases |
|---|---|
| Toezichthouder 1 (TH1) | Plant, voert de controle uit, registreert vaststellingen, maakt bestuursdocumenten op en ondertekent ze. Standaard de ingelogde gebruiker. |
| Toezichthouder 2 (TH2) | Tweede toezichthouder bij een controle; vervangt TH1 bij het ondertekenen als die er niet is. |
| Handhavingsmanager (HHM) | Leest bestuursdocumenten na (goedkeuren of terugsturen), ondertekent na TH1 waar de soort dat vraagt, bevestigt het voorstel om een handhavingsdossier te sluiten of sluit het manueel af. |
| Belanghebbende | Persoon of organisatie die bij een controle of vastgesteld feit betrokken is, per feit met één VHP-rol en nul of meer hoedanigheden (VHP-betekenis, `vhp-afstemming.md` §1). Tekent het monsternameverslag mee als hij aanwezig is. |
| TOBE | Extern systeem voor emissiepunten, analyseopdrachten en analyseresultaten. |
| VHP | Registreert handhavingsdossiers, vastgestelde feiten, stukken en beslissingen; verstuurt kennisgevingen; meldt notificaties. |

## Toestanden

| Toestand | Betekenis | Bereikt door | Begin van |
|---|---|---|---|
| **T01 aanleiding geregistreerd** | Een klacht, melding, incident of geplande opdracht staat in het stamdossier (of nog zonder stamdossier als de bron onbekend is), met een open taak | UC01 | UC02 |
| **T02 controle gepland** | Dag, toezichthouders, stamdossier en inspectietypes vastgelegd | UC02 | UC03, UC05, UC06 |
| **T03 controle voorbereid** | Informatie geselecteerd, printout gemaakt, meetapparatuur gereserveerd | UC03 | UC04, UC05, UC06 |
| **T04 monstername voorbereid** | Emissiepunt, analyseopdracht, monsternamenummer en monsternameverslag klaar | UC04 | UC05, UC08 |
| **T05 controle gestart** | Soort, toezichthouders, inspectietypes, starttijd en locatie geregistreerd; de controle is open | UC05, UC12 (heropenen) | UC06, UC07, UC08, UC09, UC10, UC12 |
| **T06 inspectietype afgehandeld** | Formulier, themagegevens en metingen voor één inspectietype ingevuld | UC07 | UC07 (volgend type), UC09, UC10, UC12 |
| **T07 monster genomen** | Monster genomen, monsternameverslag ondertekend, analyseopdracht naar TOBE verstuurd | UC08 | UC07, UC09, UC10 |
| **T08 vaststelling geregistreerd** | Een vaststelling met oordeel, belanghebbenden en (waar nodig) rechtsbrononderdeel | UC09 | UC09, UC10, UC12 |
| **T09 terreinwerk beëindigd** | Einde van het terreinbezoek geregistreerd; de controle blijft open | UC10 | UC05 (volgend terreinbezoek), UC06, UC09, UC12 |
| **T10 wacht op analyseresultaten** | Terreinwerk beëindigd, er loopt nog een analyse | UC10 | UC05 (volgend terreinbezoek), UC06, UC09, UC11, UC24 |
| **T11 analyseresultaten getoetst** | Resultaten geregistreerd en aan de norm getoetst | UC11 | UC05 (volgend terreinbezoek), UC06, UC09, UC12 |
| **T12 controle afgesloten zonder schending** | Alle vaststellingen hebben een oordeel; geen schending, of alleen een dreigende schending | UC12 | UC13, UC14, einde |
| **T13 controle afgesloten met schending** | Minstens één vaststelling met normschending, inbreuk of misdrijf (een dreigende schending alleen geeft T12) | UC12 | UC13–UC17 |
| **T14 bestuursdocument opgemaakt** | Tekst en gegevens van een bestuursdocument klaar, nog niet ondertekend | UC13–UC16, UC18, UC19, UC29, UC20 (terug) | UC20, UC21, UC16 (terug) |
| **T15 bestuursdocument goedgekeurd** | De HHM heeft het nagelezen en goedgekeurd | UC20 | UC21 |
| **T16 bestuursdocument ondertekend** | Alle vereiste handtekeningen staan erop; de inhoud ligt vast | UC21 | UC22, einde (niet opladen) |
| **T17 geregistreerd in het VHP** | Stuk (en waar nodig dossier, feiten, beslissing) in het VHP; VHP-id's bewaard | UC22, UC30 | UC17, UC19, UC23, UC26 |
| **T18 opladen mislukt** | Het VHP weigerde een of meer calls; er is een taak | UC22 | UC22 (opnieuw) |
| **T19 kennisgeving geslaagd** | Per ontvanger: kennisgeving bezorgd; een termijn loopt | UC23 | UC24, UC25 |
| **T20 kennisgeving mislukt** | Per ontvanger: niet bezorgd; er is een taak | UC23, UC27 | UC23 (opnieuw) |
| **T21 termijn verstreken** | De uitvoeringstermijn van een actiepunt is voorbij | UC24 | UC02, UC16, UC18 |
| **T22 uitvoering gemeld** | De overtreder meldt de uitvoering, met bewijs | UC25 | UC24, UC02 |
| **T23 publieke schade vastgesteld** | Publieke schade in een maatregelendossier (één per dossier) | UC17 | UC18, UC30 |
| **T24 vervolgstap geregistreerd** | Vervolgstap bij een beslissing in het VHP | UC26, UC30 | UC24 (verlengde termijn), UC30 (na een beroep) |
| **T25 feit afgehandeld** | De sporen sanctie en herstel zijn allebei gesloten (beslisdocument A3) | UC09, UC24, UC26, UC27 | UC28 |
| **T26 handhavingsdossier gesloten** | Einde van de keten | UC28 | — |
| **T27 overdracht ontvangen** | Een inspectiedienst draagt een maatregelendossier met een beveiligingsbeslissing aan ons over; de bekrachtiging moet binnen veertien dagen | UC27 | UC29 |
| **T28 overdracht aanvaard** | Het maatregelendossier is van ons | UC29 | UC17, UC18 |

## Use cases

| # | Use case | Context | Begin → eind |
|---|---|---|---|
| | **Voorbereiding** | | |
| [UC01](../src/main/input/uc01-aanleiding-registreren/usecase.md) | Aanleiding registreren | kantoor | — → T01 |
| [UC02](../src/main/input/uc02-controle-plannen/usecase.md) | Controle plannen | kantoor | T01, T21, T22 of geen (eigen initiatief) → T02 |
| [UC03](../src/main/input/uc03-controle-voorbereiden/usecase.md) | Controle inhoudelijk voorbereiden | kantoor | T02 → T03 |
| [UC04](../src/main/input/uc04-monstername-voorbereiden/usecase.md) | Monstername voorbereiden | kantoor | T03 → T04 |
| | **Uitvoering** | | |
| [UC05](../src/main/input/uc05-controle-starten/usecase.md) | Controle starten (terreincontrole of administratieve controle) | beide | T02, T03, T04 of —, of T09–T11 (volgend terreinbezoek) → T05 |
| [UC06](../src/main/input/uc06-informatie-opvragen/usecase.md) | Informatie opvragen en stukken koppelen | beide | T02–T11 (gepland of open) → ongewijzigd (+ opvolgtaak) |
| [UC07](../src/main/input/uc07-inspectietype-afhandelen/usecase.md) | Inspectietype afhandelen | beide | T05–T07 → T06 |
| [UC08](../src/main/input/uc08-monstername-uitvoeren/usecase.md) | Monstername uitvoeren | terrein | T05 (+T04) → T07 |
| [UC09](../src/main/input/uc09-vaststelling-registreren/usecase.md) | Vaststelling registreren | beide | T05–T11 (controle open) → T08 / T25 |
| [UC10](../src/main/input/uc10-terreinwerk-beeindigen/usecase.md) | Terreinwerk beëindigen | terrein | T05–T08 → T09 / T10 |
| [UC11](../src/main/input/uc11-analyseresultaten-verwerken/usecase.md) | Analyseresultaten verwerken | kantoor | T10 → T11 |
| [UC12](../src/main/input/uc12-controle-afsluiten/usecase.md) | Controle afsluiten (en heropenen) | beide | controle open → T12 / T13 / T05 (heropend) |
| | **Bestuursdocumenten opmaken** | | |
| [UC13](../src/main/input/uc13-controleverslag-opmaken/usecase.md) | Controleverslag opmaken | kantoor | T12, T13 → T14 |
| [UC14](../src/main/input/uc14-schriftelijke-raadgeving-opmaken/usecase.md) | Schriftelijke raadgeving opmaken | kantoor | T12, T13 → T14 |
| [UC15](../src/main/input/uc15-waarschuwing-opmaken/usecase.md) | Waarschuwing opmaken | kantoor | T13 → T14 |
| [UC16](../src/main/input/uc16-pv-of-verslag-van-vaststelling-opmaken/usecase.md) | Pv of verslag van vaststelling opmaken | kantoor | T13, T21, T14 (terug) → T14 |
| [UC17](../src/main/input/uc17-publieke-schade-vaststellen/usecase.md) | Publieke schade vaststellen | kantoor | T13 / T17 / T28 → T23 |
| [UC18](../src/main/input/uc18-beslissing-publieke-schade-opmaken/usecase.md) | Beslissing over publieke schade opmaken | kantoor | T23, T21, T28 → T14 |
| [UC19](../src/main/input/uc19-herstelbeslissing-nemen/usecase.md) | Herstelbeslissing nemen | kantoor | T17 (herstelprocedure) → T14 |
| | **Generieke documentketen** | | |
| [UC20](../src/main/input/uc20-bestuursdocument-nalezen/usecase.md) | Bestuursdocument nalezen | kantoor | T14 → T15 / T14 |
| [UC21](../src/main/input/uc21-bestuursdocument-ondertekenen/usecase.md) | Bestuursdocument ondertekenen | kantoor | T14 / T15 → T16 |
| [UC22](../src/main/input/uc22-bestuursdocument-opladen-vhp/usecase.md) | Bestuursdocument opladen in het VHP | systeem | T16, T18 → T17 / T18 |
| [UC23](../src/main/input/uc23-kennisgeving-versturen-en-opvolgen/usecase.md) | Kennisgeving versturen en opvolgen | kantoor + systeem | T17, T20 → T19 / T20 |
| | **Opvolging en afsluiting** | | |
| [UC24](../src/main/input/uc24-termijnen-bewaken/usecase.md) | Termijnen bewaken | systeem | T19, T10, T22 → T21 / T25 / taak |
| [UC25](../src/main/input/uc25-melding-van-uitvoering-registreren/usecase.md) | Melding van uitvoering registreren | kantoor | T19 → T22 |
| [UC26](../src/main/input/uc26-vervolgstap-registreren/usecase.md) | Vervolgstap registreren | kantoor | T17 (beslissing) → T24 / T25 |
| [UC27](../src/main/input/uc27-vhp-notificatie-verwerken/usecase.md) | VHP-notificatie verwerken | systeem | notificatie → T20 / T25 / T27 / taak |
| [UC28](../src/main/input/uc28-handhavingsdossier-afsluiten/usecase.md) | Handhavingsdossier afsluiten | systeem + kantoor | T25 → T26 |
| [UC29](../src/main/input/uc29-overdracht-evalueren-en-bekrachtigen/usecase.md) | Overdracht evalueren en beslissing bekrachtigen | kantoor | T27 → T28, T14 |
| [UC30](../src/main/input/uc30-externe-beslissing-registreren/usecase.md) | Externe beslissing of extern stuk registreren | kantoor | maatregelen- of hersteldossier → T17 / T24 |
| | **Ondersteunend** (veranderen de toestand van de keten niet; starten vanuit elke use case) | | |
| [UC91](../src/main/input/uc91-notitie-maken/usecase.md) | Notitie maken | beide | |
| [UC92](../src/main/input/uc92-taak-registreren/usecase.md) | Taak registreren | beide | |
| [UC93](../src/main/input/uc93-taak-afhandelen/usecase.md) | Taak afhandelen | beide | |
| [UC94](../src/main/input/uc94-werkvoorraad-opvolgen/usecase.md) | Werkvoorraad en dossiers opvolgen | beide | |

## De keten

```mermaid
flowchart TD
    UC01["UC01 aanleiding registreren"] -->|T01| UC02["UC02 controle plannen"]
    UC02 -->|T02| UC03["UC03 controle voorbereiden"]
    UC03 -->|T03| UC04["UC04 monstername voorbereiden"]
    UC02 -->|T02| UC05["UC05 controle starten"]
    UC03 -->|T03| UC05
    UC04 -->|T04| UC05
    ADHOC(("ad hoc")) --> UC05
    UC05 -->|T05| UC06["UC06 informatie opvragen en stukken koppelen"]
    UC05 -->|T05| UC07["UC07 inspectietype afhandelen"]
    UC06 -.->|controle open| UC07
    UC07 -->|T06 volgend type| UC07
    UC05 -->|T05| UC08["UC08 monstername uitvoeren"]
    UC08 -->|T07| UC07
    UC07 -->|T06| UC09["UC09 vaststelling registreren"]
    UC09 -->|T08| UC09
    UC07 -->|T06| UC10["UC10 terreinwerk beëindigen"]
    UC09 -->|T08| UC10
    UC10 -->|T10| UC11["UC11 analyseresultaten verwerken"]
    UC11 -->|T11| UC09
    UC10 -->|T09| UC12["UC12 controle afsluiten"]
    UC09 -->|T08| UC12
    UC11 -->|T11| UC12
    UC12 -->|T12| UC13["UC13 controleverslag"]
    UC12 -->|T12 / T13| UC14["UC14 schriftelijke raadgeving"]
    UC12 -->|T13| UC13
    UC12 -->|T13| UC15["UC15 waarschuwing"]
    UC12 -->|T13| UC16["UC16 pv / verslag van vaststelling"]
    UC12 -->|T13| UC17["UC17 publieke schade vaststellen"]
    UC17 -->|T23| UC18["UC18 beslissing publieke schade"]
    UC13 & UC14 -->|T14| UC21
    UC15 & UC16 & UC18 & UC19 -->|T14| UC20["UC20 nalezen (HHM)"]
    UC20 -->|T14 teruggestuurd| UC16
    UC20 -->|T15| UC21["UC21 ondertekenen"]
    UC21 -->|T16| UC22["UC22 opladen in het VHP"]
    UC22 -->|T18| UC22
    UC22 -->|T17| UC23["UC23 kennisgeving"]
    UC22 -->|T17 herstelprocedure| UC19["UC19 herstelbeslissing"]
    UC22 -->|T17 beslissing| UC26["UC26 vervolgstap registreren"]
    UC23 -->|T20| UC23
    UC23 -->|T19| UC24["UC24 termijnen bewaken"]
    UC24 -->|T19| UC25["UC25 melding van uitvoering"]
    UC25 -->|T22| UC24
    UC24 -->|T21 / T22: opvolgcontrole| UC02
    UC24 -->|T21 waarschuwing genegeerd| UC16
    UC24 -->|T21 aanmaning genegeerd| UC18
    UC27["UC27 VHP-notificatie verwerken"] -->|T25| UC28["UC28 handhavingsdossier afsluiten"]
    UC09 -->|actiepunt afgesloten| UC26
    UC24 -->|T25 verval of verjaring| UC28
    UC26 -->|T24 / T25| UC28
    UC27 -->|T27| UC29["UC29 overdracht evalueren en bekrachtigen"]
    UC29 -->|T28| UC17
    UC29 -->|T14 bekrachtiging| UC20
    UC17 -->|T23| UC30["UC30 externe beslissing registreren"]
    UC30 -->|T17| UC24
    UC30 -->|T24 beroep| UC30
    UC28 -->|T26| EINDE(("einde"))
    UC12 -->|T12 geen verslag| EINDE
    style ADHOC fill:#f8b622,stroke:#2E5C8A,color:#000
    style EINDE fill:#f8b622,stroke:#2E5C8A,color:#000
```

## Bestuursdocumenten: wie leest na, wie ondertekent, wat gaat naar het VHP

| Soort (`TypeBestuursdocumentEnumV3`) | Use case | Nalezen door de HHM | Ondertekenen | Naar het VHP | Opent of gebruikt |
|---|---|---|---|---|---|
| controleverslag | UC13 | nee | TH1 (of TH2) | optioneel | geen handhavingsdossier; los stuk |
| schriftelijke raadgeving | UC14 | nee | TH1 (of TH2) | voorstel: als los stuk (beslisdocument A1) | geen handhavingsdossier |
| waarschuwing | UC15 | ja | TH1 (of TH2), dan HHM | ja | **opent** een handhavingsdossier |
| proces-verbaal (aanvankelijk / navolgend) | UC16 | ja | TH1 (of TH2), dan HHM | ja | aanvankelijk: opent, behalve na een genegeerde waarschuwing (dan het dossier van de waarschuwing); navolgend: bestaand dossier |
| verslag van vaststelling (aanvankelijk / navolgend) | UC16 | ja | TH1 (of TH2), dan HHM | ja | idem |
| aanmaning, herstelschikking, bestuurlijke beveiligingsbeslissing, start herstelprocedure, … | UC18 | ja | TH1 (of TH2), dan HHM | ja | maatregelendossier |
| bestuurlijke herstelbeslissing | UC19 | ja | TH1 (of TH2), dan HHM | ja | hersteldossier |
| bekrachtigingsbeslissing | UC29 | ja | TH1 (of TH2), dan HHM | ja (vervolgstap) | maatregelendossier van een andere inspectiedienst |
| uitvoerbaar gewaarmerkte beslissing | UC26 | nee: de inhoud is al nagelezen | wie de beslissing nam of bekrachtigde (Kaderdecreet, art. 70, §1) | ja | bestaande beslissing |

Maatregelen staan altijd in een eigen beslissing en bestuursdocument, nooit alleen in een waarschuwing,
pv of verslag van vaststelling (beslisdocument, deel E). Stukken van anderen (dagvaarding, vonnis,
beroepsbeslissing, akte van art. 85, §4) maakt de applicatie niet op: ze worden geregistreerd in UC30.

Elk bestuursdocument wordt elektronisch opgemaakt en gekwalificeerd elektronisch ondertekend
(Kaderdecreet, art. 4, §1; beslisdocument A8). Voor raadgevingen, waarschuwingen en controleverslagen
is dat geen verplichting (Aansluitersbesluit, art. 1) maar een keuze van de inspectie.

## Te bevestigen

Waar deze use cases afwijken van een eerdere beslissing of van de userflows, en de open vragen per
use case: zie het [beslisdocument](beslisdocument.md), deel A en B.
