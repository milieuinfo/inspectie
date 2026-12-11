# Use cases: overzicht om te valideren met de business

Dit document vat de [use cases](use-cases.md) samen in gewone taal, om ze met de business door te
nemen. Per use case: wat de gebruiker doet, wat de applicatie doet en waar we afwijken van de
userflows. De punten die de business moet bevestigen, staan in het [beslisdocument](beslisdocument.md);
dit document verwijst ernaar met het nummer van het punt en bevat zelf geen vragen.

Stand: 11/12/2026, na een toets van de use cases aan de regelgeving, de API van het VHP, de userflows
en de beslissingen tot 10/12/2026.

## Hoe we valideren

Per fase overlopen we met de business:

1. **Klopt het doel?** Is dit wat de gebruiker op dat moment wil bereiken?
2. **Klopt het verloop?** Volgt de applicatie de manier van werken van de inspectie, en ontbreekt er
   geen stap?
3. **Kloppen de afwijkingen?** Waar de use case afwijkt van de userflow, volgt dat uit de regelgeving,
   de API van het VHP of een beslissing. De business bevestigt dat ze die afwijking kan volgen.
4. **Beslispunten.** De punten uit het beslisdocument die bij de fase horen.

De volledige beschrijving staat telkens in de use case zelf (`src/main/input/ucNN-…/usecase.md`).

## Wat er bij de toets van 11/12/2026 veranderde

De toets bracht deze aanvullingen, die de business best ook bekijkt:

| Use case | Aanvulling | Grond |
|---|---|---|
| UC05 | Een bewoonde ruimte (ook een bedrijfsruimte met een privékarakter) betreden kan alleen met schriftelijke toestemming of een machtiging van de politierechter, tussen 5 en 21 uur | Kaderdecreet, art. 18 |
| UC08 | Een monster bestaat uit twee delen; het deel voor de tegenanalyse wordt ter plaatse, tegen ontvangstbewijs, aan de exploitant overhandigd | Omgevingshandhavingsbesluit, bijlage 2, art. 12 en 16 |
| UC09 | Bewijsstukken in bewaring nemen, met een akte van bewaring en een afschrift voor de houder | Kaderdecreet, art. 17; beslisdocument B16 |
| UC12, UC13, UC24 | Na elk bezoek aan een GPBV-installatie is een verslag verplicht: binnen 60 dagen aan de exploitant, binnen 4 maanden openbaar; de applicatie maakt daarvoor een taak | Omgevingshandhavingsbesluit, bijlage 5, art. 7; beslisdocument A7 |
| UC18 | Bij een beveiligingsbeslissing vraagt het VHP ook of er verzegeld werd en of de beslissing mondeling genomen werd; bij een beslissing op een handhavingsverzoek of het verzoek ontvankelijk is | API van het VHP; Kaderdecreet, art. 63, §4 en 67, §1 |
| UC21 | Ook de bekrachtigingsbeslissing (TH1, dan HHM) en de uitvoerbaar gewaarmerkte beslissing (wie de beslissing nam) staan in de tabel van ondertekenaars | beslisdocument A8; Kaderdecreet, art. 70 |
| UC24 | Een termijn loopt vanaf de dag na de kennisgeving; bij een aangetekende zending vanaf de dag na de derde werkdag na de afgifte | Kaderdecreet, art. 7 |
| UC17 | De aanname dat elke inspecteur herstelinstantie is, staat ter bevestiging | beslisdocument A14 |

Daarnaast zijn de begin- en eindtoestanden van de use cases en het overzicht in
[use cases](use-cases.md) gelijkgetrokken.

## 1. Voorbereiding

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC01 Aanleiding registreren | registreert een klacht, melding, incident of een opdracht volgens planning bij een stamdossier | maakt een taak met deadline; laat een aanleiding zonder gekende bron toe | de klager hangt aan de aanleiding; of en hoe hij bij een feit belanghebbende wordt, ligt nog voor | A4, A5, A6, B1 |
| UC02 Controle plannen | kiest dag, locatie, toezichthouders, stamdossier en inspectietypes | stelt de inspectietypes en de openstaande actiepunten voor | plannen kan ook op eigen initiatief, zonder taak | B2, B17 |
| UC03 Controle voorbereiden | selecteert informatie uit het stamdossier en eerdere controles, reserveert meetapparatuur | maakt een printout en laadt de gegevens voor mobiel gebruik | informatie opvragen bij externen gebeurt bij de controle zelf (UC06), ook vóór het bezoek | B3 |
| UC04 Monstername voorbereiden | kiest of maakt het emissiepunt, laat de analyseopdracht maken | maakt het monsternameverslag en een opvolgtaak voor het analyseverslag | — | B4, B5 |

## 2. Uitvoering van de controle

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC05 Controle starten | opent de controle, terreincontrole of administratieve controle (soort uit de planning), bevestigt toezichthouders en inspectietypes | registreert starttijd en locatie: van het toestel op het terrein, van de exploitatie op kantoor | één use case voor elke soort; voorbereiding, terreinbezoek en verwerking zijn één controle; ketentoezicht: elk transport een aparte controle; betreding van bewoonde ruimtes (zie hoger) | B18, B19, B20 |
| UC06 Informatie opvragen en stukken koppelen | vraagt informatie op, kijkt zelfcontrole na of koppelt stukken, bij elke soort controle | maakt een opvolgtaak voor gevraagde informatie | een stap binnen de controle, geen aparte controle | B6, B19 |
| UC07 Inspectietype afhandelen | vult per thema het formulier, de gegevens en de metingen in | berekent afgeleide waarden; laat een thema zonder formulier toe | — | B7 |
| UC08 Monstername uitvoeren | neemt het monster, laat het verslag tekenen | stuurt verslag en analyseopdracht naar TOBE | tegenanalyse (zie hoger) | B4 |
| UC09 Vaststelling registreren | legt een vaststelling vast met oordeel, belanghebbenden, rechtsgrond, locatie en stukken | stelt standaardwaarden voor; koppelt aan een feit dat blijft duren of maakt een nieuw feit | vaststellingen kunnen zolang de controle open is, ook op kantoor; in bewaring nemen (zie hoger) | A1, A2, B16 |
| UC10 Terreinwerk beëindigen | sluit het bezoek af | toont wat nog ontbreekt; de controle blijft open | — | — |
| UC11 Analyseresultaten verwerken | koppelt het analyseverslag | toetst de resultaten aan de normen | — | B8 |
| UC12 Controle afsluiten | sluit de controle af | controleert de volledigheid en bepaalt of er een schending is; maakt de taak voor een GPBV-verslag | heropenen kan zolang er geen ondertekend document op steunt | — |

## 3. Bestuursdocumenten opmaken

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC13 Controleverslag opmaken | maakt een verslag van een controle | neemt de gegevens uit de controle over | optioneel, behalve bij GPBV-installaties; opladen in het VHP is optioneel | A7 |
| UC14 Schriftelijke raadgeving opmaken | richt een raadgeving bij een dreigende schending | — | een dreigende schending gaat niet naar het VHP | A1 |
| UC15 Waarschuwing opmaken | richt een waarschuwing met actiepunten en termijnen | geeft een waarschuwingsnummer; de waarschuwing opent een handhavingsdossier | wordt de termijn genegeerd, dan volgt het pv in hetzelfde dossier | A1, B9 |
| UC16 Pv of verslag van vaststelling opmaken | selecteert vaststellingen en stukken | geeft het pv-nummer, kiest pv of verslag van vaststelling, controleert de VHP-velden | een navolgend stuk bevat nooit nieuwe feiten | A1, A2, A10, B10 |
| UC17 Publieke schade vaststellen | beschrijft de publieke schade in een maatregelendossier | neemt gegevens uit de feiten over | feiten mogen uit meerdere handhavingsdossiers komen | A14 |
| UC18 Beslissing over publieke schade opmaken | kiest de soort beslissing en het instrument, formuleert de maatregelen | vult de standaardwaarden van het instrument in | maatregelen staan altijd in een eigen beslissing | A12, A14, B11 |
| UC19 Herstelbeslissing nemen | registreert verweer en hoorzitting, neemt de herstelbeslissing | maakt een hersteldossier per adressant | — | — |

## 4. Documentketen

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC20 Bestuursdocument nalezen | de HHM keurt goed of stuurt terug | plaatst het document in de werkvoorraad van de HHM | — | A8 |
| UC21 Bestuursdocument ondertekenen | TH1 (of TH2) en waar nodig de HHM ondertekenen | bepaalt de ondertekenaars uit de soort | gekwalificeerde handtekening ook waar ze niet verplicht is | A8 |
| UC22 Opladen in het VHP | — | registreert dossier, feiten, belanghebbenden, locaties, rechtsgrond en stuk in het VHP; maakt een taak bij een fout | zoekt eerst een bestaand dossier | — |
| UC23 Kennisgeving | kiest de ontvangers | verstuurt via het VHP en volgt per ontvanger op | ook externe entiteiten via het VHP | A9, A10 |

## 5. Opvolging en afsluiting

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC24 Termijnen bewaken | — | berekent einddatums, toont naderende termijnen, maakt opvolgtaken, bewaakt verval en verjaring | — | A3, A11, A14, B12, B15 |
| UC25 Melding van uitvoering registreren | registreert de melding en de bewijsstukken | maakt een opvolgtaak | — | B13 |
| UC26 Vervolgstap registreren | registreert attest, verlenging, beroep, opheffing of uitvoerbaar waarmerken | geeft de vervolgstap door aan het VHP | — | A15, C8 |
| UC27 VHP-notificatie verwerken | — | leest beslissingen, kennisgevingen en overdrachten van anderen in | — | A13 |
| UC28 Handhavingsdossier afsluiten | de HHM bevestigt of sluit manueel, met een reden | stelt de afsluiting voor als alle feiten afgehandeld zijn | — | A3 |
| UC29 Overdracht evalueren en bekrachtigen | aanvaardt of weigert een overdracht, maakt de bekrachtiging op | toont de termijn van veertien dagen | — | A14 |
| UC30 Externe beslissing registreren | registreert een dagvaarding, vonnis, beroep of akte van een ander | kijkt eerst na of het al in het VHP staat | — | — |

## 6. Ondersteunend

| Use case | Wat de gebruiker doet | Beslispunten |
|---|---|---|
| UC91 Notitie maken | legt op elk moment een notitie vast, zonder het werk te verliezen | — |
| UC92 Taak registreren | maakt een taak met deadline en prioriteit | — |
| UC93 Taak afhandelen | voert een taak uit of sluit ze af | — |
| UC94 Werkvoorraad opvolgen | ziet wat moet gebeuren, voor zichzelf of het team | A3, B14 |

## Niet na te gaan

De lijst van 28 instrumenten van de business is niet in het project opgenomen. Van de instrumenten 1
tot 3, 11, 18 en 27 is daardoor niet na te gaan of een use case ze dekt; de andere staan in de
[thesaurus](https://milieuinfo.github.io/inspectie/begrippen/) en in UC18, UC19, UC26 en UC29.
