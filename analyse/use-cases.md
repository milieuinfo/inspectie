# Use cases van de inspectie-applicatie

Dit werkdocument beschrijft de use cases van de nieuwe applicatie (DBS) voor de inspecteurs van het
departement Omgeving: van de aanleiding tot het afsluiten van het handhavingsdossier. De use cases
sluiten op elkaar aan: elke use case vertrekt van een **toestand** en eindigt in een of meer
toestanden, en een eindtoestand is de begintoestand van een volgende use case. Zo vormen ze één
keten, met vertakkingen en lussen.

Per use case staat de beschrijving in `src/main/input/ucNN-<naam>/usecase.md`. Het datavoorbeeld dat
later bij een use case hoort, komt in dezelfde map. Wanneer elke use case opgeleverd wordt, en voor wie,
staat in het [releaseplan](releaseplan.yml) (voorstel).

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
| A3 | Scope: van de **aanleiding** tot het **afsluiten van het handhavingsdossier**, met bestuursdocumenten, maatregelen en de opvolging van actiepunten. DBS ondersteunt **elke soort maatregel en beslissing die het VHP kent** voor een toezichthouder of herstelinstantie (beslisdocument, deel E, 16/12/2026). Buiten scope: onmiddellijke inning, oude VCRO-dossiers van vóór 1/4/2026, het nabouwen van VHP-domein (handhavingsbeslissing, sanctiedossier, recidive), het gemeentelijk vergunningenregister. |
| A4 | Voorrang bij tegenstrijdigheid: **regelgeving > API van het VHP > beslissingen in het beslisdocument > userflows**. Een afwijking van een userflow staat in de use case. |
| A5 | **Context** per use case: *terrein* (gebeurt op het terrein, bv. een bedrijfsbezoek), *kantoor*, *beide* of *systeem*. **Mobiel gebruik is nooit verplicht**: wat op het terrein gebeurt, kan altijd achteraf op een pc geregistreerd worden (afspraak 11/12/2026); alleen de standaardwaarden verschillen (tijd en locatie van het toestel, of ingegeven). |
| A6 | **Systemen:** DBS is de nieuwe applicatie; **TOBE** is het externe systeem voor monstername en analyse (emissiepunten, analyseopdracht, resultaten, nu per mail); het **VHP** is het Vlaams Handhavingsplatform. |
| A7 | **Actoren:** toezichthouder 1 (TH1, de ingelogde inspecteur), toezichthouder 2 (TH2, eventueel extern), **handhavingsmanager (HHM)**, belanghebbende. Onze dienst is toezichthouder en **herstelinstantie** (DABM, art. 16.1.3); DBS registreert in het VHP altijd als onze eigen entiteit. Sommige personen hebben alleen de bevoegdheid van toezichthouder, anderen beide: DBS houdt dat niet bij en dwingt het niet af, iedereen kent zijn eigen bevoegdheid (beslisdocument A14). |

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

In een **rustpunt** mag het werk blijven liggen; elke release moet het werk dat ze start tot een
rustpunt kunnen brengen ([releaseplan](releaseplan.yml)). Welke use cases een toestand bereiken en
erin beginnen, volgt uit het blok `begin`/`eind` bovenaan elke `usecase.md`; op de site staat het
hieronder in de kolommen *Bereikt door* en *Begin van*.

| Toestand | Betekenis | Rustpunt |
|---|---|---|
| **T01 aanleiding geregistreerd** | Een klacht, melding, incident, handhavingsverzoek of geplande opdracht staat in het stamdossier (of nog zonder stamdossier als de bron onbekend is), met een open taak |  |
| **T02 controle gepland** | Dag, toezichthouders, stamdossier en inspectietypes vastgelegd |  |
| **T03 controle voorbereid** | Informatie geselecteerd, printout gemaakt, meetapparatuur gereserveerd |  |
| **T04 monstername voorbereid** | Emissiepunt, analyseopdracht, monsternamenummer en monsternameverslag klaar |  |
| **T05 controle gestart** | Soort, toezichthouders, inspectietypes, starttijd en locatie geregistreerd; de controle is open |  |
| **T06 inspectietype afgehandeld** | Formulier, themagegevens en metingen (waarnemingen over de objecten) voor één inspectietype ingevuld |  |
| **T07 monster genomen** | Monster genomen, monsternameverslag ondertekend, analyseopdracht naar TOBE verstuurd |  |
| **T08 vaststelling geregistreerd** | Een vaststelling met (of nog zonder) oordeel; bij een schending gekoppeld aan een nieuw of bestaand vastgesteld feit met belanghebbenden en rechtsbrononderdeel |  |
| **T09 terreinwerk beëindigd** | Einde van het terreinbezoek geregistreerd; de controle blijft open |  |
| **T10 wacht op analyseresultaten** | Terreinwerk beëindigd, er loopt nog een analyse |  |
| **T11 analyseresultaten getoetst** | Resultaten geregistreerd en aan de norm getoetst |  |
| **T12 controle afgesloten zonder schending** | Alle vaststellingen hebben een oordeel; alleen *controle geen schending* of een dreigende schending | ja |
| **T13 controle afgesloten met schending** | Minstens één vaststelling met normschending, inbreuk of misdrijf (een dreigende schending alleen geeft T12) |  |
| **T14 bestuursdocument opgemaakt** | Tekst en gegevens van een bestuursdocument klaar, nog niet ondertekend |  |
| **T15 bestuursdocument goedgekeurd** | De HHM heeft het nagelezen en goedgekeurd |  |
| **T16 bestuursdocument ondertekend** | Alle vereiste handtekeningen staan erop; de inhoud ligt vast | ja |
| **T17 geregistreerd in het VHP** | Stuk (en waar nodig dossier, feiten, beslissing) in het VHP; VHP-id's bewaard |  |
| **T18 opladen mislukt** | Het VHP weigerde een of meer calls; er is een taak |  |
| **T19 kennisgeving geslaagd** | Per ontvanger: kennisgeving bezorgd; een termijn loopt |  |
| **T20 kennisgeving mislukt** | Per ontvanger: niet bezorgd; er is een taak |  |
| **T21 termijn verstreken** | De uitvoeringstermijn van een actiepunt is voorbij |  |
| **T22 uitvoering gemeld** | De overtreder meldt de uitvoering, met bewijs |  |
| **T23 publieke schade vastgesteld** | Publieke schade in een maatregelendossier (één per dossier) |  |
| **T24 vervolgstap geregistreerd** | Vervolgstap bij een beslissing in het VHP |  |
| **T25 feit afgehandeld** | De sporen sanctie en herstel zijn allebei gesloten (beslisdocument A3) |  |
| **T26 handhavingsdossier gesloten** | Einde van de keten; de HHM kan het dossier heropenen, met een reden (UC28, beslisdocument A3) | ja |
| **T27 overdracht ontvangen** | Een inspectiedienst draagt een maatregelendossier met een beveiligingsbeslissing aan ons over; de bekrachtiging moet binnen veertien dagen |  |
| **T28 overdracht aanvaard** | Het maatregelendossier is van ons |  |

## Use cases

Op de site staan hier ook de begin- en eindtoestanden (uit elke `usecase.md`) en de releases
(uit het [releaseplan](releaseplan.yml)).

| # | Use case | Context |
|---|---|---|
| | **Voorbereiding** | |
| [UC01](../src/main/input/uc01-aanleiding-registreren/usecase.md) | Aanleiding registreren | kantoor |
| [UC02](../src/main/input/uc02-controle-plannen/usecase.md) | Controle plannen | kantoor |
| [UC03](../src/main/input/uc03-controle-voorbereiden/usecase.md) | Controle inhoudelijk voorbereiden | kantoor |
| [UC04](../src/main/input/uc04-monstername-voorbereiden/usecase.md) | Monstername voorbereiden | kantoor |
| | **Uitvoering** | |
| [UC05](../src/main/input/uc05-controle-starten/usecase.md) | Controle starten (terreincontrole of administratieve controle) | beide |
| [UC06](../src/main/input/uc06-informatie-opvragen/usecase.md) | Informatie opvragen en zelfcontrole nakijken (bij een geplande of open controle; verandert de toestand niet) | beide |
| [UC07](../src/main/input/uc07-inspectietype-afhandelen/usecase.md) | Inspectietype afhandelen | beide |
| [UC08](../src/main/input/uc08-monstername-uitvoeren/usecase.md) | Monstername uitvoeren | terrein |
| [UC09](../src/main/input/uc09-vaststelling-registreren/usecase.md) | Vaststelling registreren | beide |
| [UC10](../src/main/input/uc10-terreinwerk-beeindigen/usecase.md) | Terreinwerk beëindigen | terrein |
| [UC11](../src/main/input/uc11-analyseresultaten-verwerken/usecase.md) | Analyseresultaten verwerken | kantoor |
| [UC12](../src/main/input/uc12-controle-afsluiten/usecase.md) | Controle afsluiten (en heropenen) | beide |
| | **Bestuursdocumenten opmaken** | |
| [UC13](../src/main/input/uc13-controleverslag-opmaken/usecase.md) | Controleverslag opmaken | kantoor |
| [UC14](../src/main/input/uc14-schriftelijke-raadgeving-opmaken/usecase.md) | Schriftelijke raadgeving opmaken | kantoor |
| [UC15](../src/main/input/uc15-waarschuwing-opmaken/usecase.md) | Waarschuwing opmaken | kantoor |
| [UC16](../src/main/input/uc16-pv-of-verslag-van-vaststelling-opmaken/usecase.md) | Pv of verslag van vaststelling opmaken | kantoor |
| [UC17](../src/main/input/uc17-publieke-schade-vaststellen/usecase.md) | Publieke schade vaststellen | kantoor |
| [UC18](../src/main/input/uc18-beslissing-publieke-schade-opmaken/usecase.md) | Beslissing over publieke schade opmaken | kantoor |
| [UC19](../src/main/input/uc19-herstelbeslissing-nemen/usecase.md) | Herstelbeslissing nemen | kantoor |
| | **Generieke documentketen** | |
| [UC20](../src/main/input/uc20-bestuursdocument-nalezen/usecase.md) | Bestuursdocument nalezen | kantoor |
| [UC21](../src/main/input/uc21-bestuursdocument-ondertekenen/usecase.md) | Bestuursdocument ondertekenen | kantoor |
| [UC22](../src/main/input/uc22-bestuursdocument-opladen-vhp/usecase.md) | Bestuursdocument opladen in het VHP | systeem |
| [UC23](../src/main/input/uc23-kennisgeving-versturen-en-opvolgen/usecase.md) | Kennisgeving versturen en opvolgen | kantoor + systeem |
| | **Opvolging en afsluiting** | |
| [UC24](../src/main/input/uc24-termijnen-bewaken/usecase.md) | Termijnen bewaken | systeem |
| [UC25](../src/main/input/uc25-melding-van-uitvoering-registreren/usecase.md) | Melding van uitvoering registreren | kantoor |
| [UC26](../src/main/input/uc26-vervolgstap-registreren/usecase.md) | Vervolgstap registreren | kantoor |
| [UC27](../src/main/input/uc27-vhp-notificatie-verwerken/usecase.md) | VHP-notificatie verwerken | systeem |
| [UC28](../src/main/input/uc28-handhavingsdossier-afsluiten/usecase.md) | Handhavingsdossier afsluiten | systeem + kantoor |
| [UC29](../src/main/input/uc29-overdracht-evalueren-en-bekrachtigen/usecase.md) | Overdracht evalueren en beslissing bekrachtigen | kantoor |
| [UC30](../src/main/input/uc30-externe-beslissing-registreren/usecase.md) | Externe beslissing of extern stuk registreren | kantoor |
| [UC31](../src/main/input/uc31-handhavingsdossiers-uit-vhp-inlezen/usecase.md) | Handhavingsdossiers uit het VHP inlezen (voorstel) | systeem |
| [UC32](../src/main/input/uc32-handhavingsverzoek-behandelen/usecase.md) | Handhavingsverzoek behandelen | kantoor |
| | **Ondersteunend** (veranderen de toestand van de keten niet; starten vanuit elke use case) | |
| [UC91](../src/main/input/uc91-notitie-maken/usecase.md) | Notitie maken | beide |
| [UC92](../src/main/input/uc92-taak-registreren/usecase.md) | Taak registreren | beide |
| [UC93](../src/main/input/uc93-taak-afhandelen/usecase.md) | Taak afhandelen | beide |
| [UC94](../src/main/input/uc94-werkvoorraad-opvolgen/usecase.md) | Werkvoorraad en dossiers opvolgen | beide |
| [UC95](../src/main/input/uc95-stuk-opladen-en-beheren/usecase.md) | Stuk opladen en beheren (voorstel) | beide |
| [UC96](../src/main/input/uc96-handhavingsdossiers-raadplegen/usecase.md) | Handhavingsdossiers raadplegen (voorstel) | beide |
| | **Beheer** (buiten de keten; voorstel) | |
| [UC81](../src/main/input/uc81-sjabloon-beheren/usecase.md) | Sjabloon beheren | kantoor |
| [UC82](../src/main/input/uc82-inspectieformulier-beheren/usecase.md) | Inspectieformulier per inspectietype beheren | kantoor |
| [UC83](../src/main/input/uc83-keuzelijsten-beheren/usecase.md) | Keuzelijsten beheren | kantoor |
| [UC84](../src/main/input/uc84-controleprogramma-beheren/usecase.md) | Controleplan en programma's voor routinematige controles beheren (later) | kantoor |
| | **Rapportering** (buiten de keten; voorstel) | |
| [UC71](../src/main/input/uc71-kerncijfers-raadplegen/usecase.md) | Kerncijfers raadplegen | kantoor |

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
    UC05 -->|T05| UC06["UC06 informatie opvragen en zelfcontrole nakijken"]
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
    UC22 -->|T14 uitvoerbaar waarmerken| UC21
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
    UC01 -->|T01 handhavingsverzoek| UC32["UC32 handhavingsverzoek behandelen"]
    UC12 -->|T12 / T13 na een verzoek| UC32
    UC32 -->|T23| UC18
    UC28 -->|T26| EINDE(("einde"))
    UC12 -->|T12 geen verslag| EINDE
    style ADHOC fill:#f8b622,stroke:#2E5C8A,color:#000
    style EINDE fill:#f8b622,stroke:#2E5C8A,color:#000
```

## Bestuursdocumenten: wie leest na, wie ondertekent, wat gaat naar het VHP

| Soort (`TypeBestuursdocumentEnumV3`) | Use case | Nalezen door de HHM | Ondertekenen | Naar het VHP | Opent of gebruikt |
|---|---|---|---|---|---|
| controleverslag | UC13 | nee | TH1 (of TH2) | optioneel; na een GPBV-bezoek verplicht ter kennis van de exploitant | geen handhavingsdossier; los stuk |
| schriftelijke raadgeving | UC14 | nee | TH1 (of TH2) | voorstel: als los stuk (beslisdocument A1) | geen handhavingsdossier |
| waarschuwing | UC15 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja | **opent** een handhavingsdossier |
| proces-verbaal (aanvankelijk / navolgend) | UC16 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja | aanvankelijk: opent, behalve na een genegeerde waarschuwing (dan het dossier van de waarschuwing); navolgend: bestaand dossier |
| verslag van vaststelling (aanvankelijk / navolgend) | UC16 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja | idem |
| aanmaning, herstelschikking, bestuurlijke beveiligingsbeslissing, start herstelprocedure, … | UC18 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja | maatregelendossier |
| bestuurlijke herstelbeslissing | UC19 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja | hersteldossier |
| bekrachtigingsbeslissing | UC29 | ja | TH1 (of TH2), dan een HHM uit de ondertekengroep | ja (vervolgstap) | eigen maatregelendossier, of een overgedragen maatregelendossier van een andere inspectiedienst |
| uitvoerbaar gewaarmerkte beslissing | UC22, meteen na het opladen van een schriftelijke beveiligings- of herstelbeslissing | nee: de inhoud is al nagelezen | wie de beslissing nam of bekrachtigde (Kaderdecreet, art. 70, §1) | ja, met de waarmerking; de kennisgeving is de betekening (art. 70, §2) | bestaande beslissing |

Maatregelen staan altijd in een eigen beslissing en bestuursdocument, nooit alleen in een waarschuwing,
pv of verslag van vaststelling (beslisdocument, deel E). Stukken van anderen (dagvaarding, vonnis,
beroepsbeslissing, akte van art. 85, §4) maakt de applicatie niet op: ze worden geregistreerd in UC30.

Elk bestuursdocument wordt elektronisch opgemaakt en gekwalificeerd elektronisch ondertekend
(Kaderdecreet, art. 4, §1; beslisdocument A8). Voor raadgevingen, waarschuwingen en controleverslagen
is dat geen verplichting (Aansluitersbesluit, art. 1) maar een keuze van de inspectie.

Er wordt ondertekend via Digitaal Ondertekenen van Digitaal Vlaanderen (UC21; releaseplan, V12). De HHM
tekent als lid van de **ondertekengroep** van de dienst: wie van de groep er is, tekent. Een
toezichthouder tekent persoonlijk, zonder delegatie. Werkt Digitaal Ondertekenen of de koppeling niet,
dan is er altijd de **noodprocedure**: downloaden, buiten de applicatie gekwalificeerd ondertekenen en
opnieuw opladen; de applicatie controleert of de handtekening geldig en gekwalificeerd is en de inhoud
ongewijzigd.

## Te bevestigen

Waar deze use cases afwijken van een eerdere beslissing of van de userflows, en de open vragen per
use case: zie het [beslisdocument](beslisdocument.md), deel A en B.
