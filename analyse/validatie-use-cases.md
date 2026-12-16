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

## Volgorde

We valideren in de volgorde van het [releaseplan](releaseplan.yml) (een voorstel, beslisdocument A16):
eerst de use cases van release 1, dan die van release 2, enzovoort. Zo is wat het eerst gebouwd wordt
ook het eerst bevestigd. Op de site staat bij elke use case de release, en hieronder per release welke
use cases erbij komen.

<!-- releaseplan: volgorde -->

## Wat er bij de toets van 11/12/2026 veranderde

De toets bracht deze aanvullingen, die de business best ook bekijkt:

| Use case | Aanvulling | Grond |
|---|---|---|
| UC05, UC95 | Een bewoonde ruimte (ook een bedrijfsruimte met een privékarakter) betreden kan alleen met schriftelijke toestemming of een machtiging van de politierechter, tussen 5 en 21 uur; de toestemming of machtiging is een stuk bij de controle (UC95) | Kaderdecreet, art. 18 |
| UC08 | Een monster bestaat uit twee delen; het deel voor de tegenanalyse wordt ter plaatse, tegen ontvangstbewijs, aan de exploitant overhandigd | Omgevingshandhavingsbesluit, bijlage 2, art. 12 en 16 |
| UC09 | Bewijsstukken in bewaring nemen, met een akte van bewaring en een afschrift voor de houder | Kaderdecreet, art. 17; beslisdocument B16 |
| UC12, UC13, UC24 | Na elk bezoek aan een GPBV-installatie is een verslag verplicht: binnen 60 dagen aan de exploitant, binnen 4 maanden openbaar; de applicatie maakt daarvoor een taak | Omgevingshandhavingsbesluit, bijlage 5, art. 7; beslisdocument A7 |
| UC18 | Bij een beveiligingsbeslissing vraagt het VHP ook of er verzegeld werd en of de beslissing mondeling genomen werd; bij een beslissing op een handhavingsverzoek of het verzoek ontvankelijk is | API van het VHP; Kaderdecreet, art. 63, §4 en 67, §1 |
| UC21 | Ook de bekrachtigingsbeslissing (TH1, dan HHM) en de uitvoerbaar gewaarmerkte beslissing (wie de beslissing nam) staan in de tabel van ondertekenaars | beslisdocument A8; Kaderdecreet, art. 70 |
| UC24 | Een termijn loopt vanaf de dag na de kennisgeving; bij een aangetekende zending vanaf de dag na de derde werkdag na de afgifte | Kaderdecreet, art. 7 |
| UC17, UC18, UC29 | De dienst is herstelinstantie; DBS houdt niet bij wie persoonlijk bevoegd is. Bij een beveiligingsbeslissing stelt DBS een bekrachtiging voor; wie beslist, wijst ze toe aan de collega die bekrachtigt (binnen 14 dagen) | Kaderdecreet, art. 67, §2; beslisdocument A14 |

Daarnaast zijn de begin- en eindtoestanden van de use cases en het overzicht in
[use cases](use-cases.md) gelijkgetrokken.

## Wat er bij de toets van 14/12/2026 veranderde

De toets van UC20–UC24, aan het Kaderdecreet, het Omgevingshandhavingsbesluit, de API en de Confluence van
het VHP en de documentatie van Digitaal Ondertekenen, bracht deze aanvullingen (beslisdocument, deel E):

| Use case | Aanvulling | Grond |
|---|---|---|
| UC22, UC21, UC23, UC26 | Een schriftelijke beveiligings- of herstelbeslissing wordt meteen na het opladen uitvoerbaar gewaarmerkt; de kennisgeving van het gewaarmerkte stuk is de betekening, zodat termijnen en dwangsom vanaf de dag erna lopen. Niet uitgevoerd: de titel naar de gerechtsdeurwaarder | Kaderdecreet, art. 70, §1–§4; Confluence van het VHP |
| UC22, UC23 | Rollen en ontvangers per soort stuk: verplichte ontvangers (parket, beboetingsinstantie, herstelinstantie, adressanten, exploitant bij een GPBV-verslag) kunnen niet uitgevinkt worden, voorgestelde wel | Kaderdecreet, art. 9, §2, §4 en §5; beslisdocument A10 |
| UC23 | Verzendoptie per soort stuk (aangetekend, met ontvangstbevestiging of niet aangetekend); de datum op het ontvangstbewijs wordt in het VHP ingevuld | Kaderdecreet, art. 7, 67 en 70; API van het VHP |
| UC24 | De datum van kennisgeving hangt af van de manier van verzenden en is zo gekozen dat een termijn nooit te vroeg begint; werkdagen volgens een kalender | Kaderdecreet, art. 7; beslisdocument B17, C11 |
| UC20, UC21 | De HHM leest na en tekent als lid van een ondertekengroep van de dienst; toezichthouders tekenen persoonlijk; ondertekenen via Digitaal Ondertekenen, met een noodprocedure die altijd beschikbaar is | Documentatie van Digitaal Ondertekenen; Kaderdecreet, art. 4, §1 |
| UC20, UC24 | De uiterste datums van een bekrachtiging (veertien dagen) en van de bevestiging van een mondelinge beveiligingsbeslissing (vijf werkdagen) staan in de werkvoorraad en worden bewaakt | Kaderdecreet, art. 67, §1 en §2 |

## 1. Voorbereiding

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC01 Aanleiding registreren | registreert een klacht, melding, incident, handhavingsverzoek of een opdracht volgens planning bij een stamdossier | maakt een taak met deadline; laat een aanleiding zonder gekende bron toe | de klager hangt aan de aanleiding en gaat niet naar het VHP, tenzij hij zelf bij een feit betrokken is | A4, A5, A6, B1 |
| UC02 Controle plannen | kiest dag, locatie, toezichthouders, stamdossier en inspectietypes; plant een ketentoezichtactie | stelt de inspectietypes en de openstaande actiepunten voor | plannen kan ook op eigen initiatief, zonder taak; ketentoezichtactie zonder stamdossier | B2, B18, B22 |
| UC03 Controle voorbereiden | selecteert informatie uit het stamdossier en eerdere controles, reserveert meetapparatuur | maakt een printout en laadt de gegevens voor mobiel gebruik | informatie opvragen bij externen gebeurt bij de controle zelf (UC06), ook vóór het bezoek | B3 |
| UC04 Monstername voorbereiden | kiest of maakt het emissiepunt, laat de analyseopdracht maken | maakt het monsternameverslag en een opvolgtaak voor het analyseverslag | — | B4, B5 |

## 2. Uitvoering van de controle

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC05 Controle starten | opent de controle, terreincontrole of administratieve controle (soort uit de planning), bevestigt toezichthouders en inspectietypes | registreert starttijd en locatie: van het toestel op het terrein, van de exploitatie op kantoor | één use case voor elke soort; voorbereiding, terreinbezoek en verwerking zijn één controle; ketentoezicht als eigen hoofdscenario: *volgend transport* start met één klik een voorgevulde controle per transport, met de vervoerder als stamdossier, en beëindigt het vorige bezoek | B19, B20, B21, B22 |
| UC06 Informatie opvragen en zelfcontrole nakijken | vraagt informatie op of kijkt zelfcontrole na, bij elke soort controle; laadt een antwoord op vanuit de vraag of de taak | maakt een opvolgtaak; koppelt een antwoord automatisch en sluit de taak | een stap binnen de controle, geen aparte controle; stukken via UC95 | B6, B20 |
| UC07 Inspectietype afhandelen | vult per thema het formulier in: kiest het object, registreert de gegevens en de metingen; start een vaststelling vanuit een gegeven | berekent afgeleide waarden; laat een thema zonder formulier toe; emissiepunten alleen uit RIEPR of TOBE, met een taak als het punt nog ontbreekt | — | B7, A19 |
| UC08 Monstername uitvoeren | neemt het monster, laat het verslag tekenen | stuurt verslag en analyseopdracht naar TOBE | tegenanalyse (zie hoger) | B4 |
| UC09 Vaststelling registreren | legt een vaststelling vast, vanuit een gegeven of los, met een van vijf oordelen, de waarnemingen, locatie en stukken; bij een schending het feit met belanghebbenden en rechtsgrond | vult voor vanuit het gegeven; stelt een bestaand feit of een eerdere dreigende schending voor, of maakt een nieuw feit | vaststellingen kunnen zolang de controle open is, ook op kantoor; in bewaring nemen (zie hoger) | A1, A2, A19, B16 |
| UC10 Terreinwerk beëindigen | sluit het bezoek af | toont wat nog ontbreekt; de controle blijft open | — | — |
| UC11 Analyseresultaten verwerken | koppelt het analyseverslag | toetst de resultaten aan de normen | — | B8 |
| UC12 Controle afsluiten | sluit de controle af | controleert de volledigheid en bepaalt of er een schending is; maakt de taak voor een GPBV-verslag | heropenen kan zolang er geen ondertekend document op steunt | — |

## 3. Bestuursdocumenten opmaken

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC13 Controleverslag opmaken | maakt een verslag van een controle | neemt de gegevens uit de controle over | optioneel, behalve bij GPBV-installaties; opladen in het VHP is optioneel, standaard uit (aan bij een GPBV-verslag) | A7 |
| UC14 Schriftelijke raadgeving opmaken | richt een raadgeving bij een dreigende schending | — | een dreigende schending gaat niet naar het VHP; de raadgeving opladen is optioneel, standaard aan | A1 |
| UC15 Waarschuwing opmaken | richt een waarschuwing met actiepunten en termijnen | geeft een waarschuwingsnummer; de waarschuwing opent een handhavingsdossier | wordt de termijn genegeerd, dan volgt het pv in hetzelfde dossier | A1, B9 |
| UC16 Pv of verslag van vaststelling opmaken | selecteert vaststellingen en stukken | geeft het pv-nummer, kiest pv of verslag van vaststelling, controleert de VHP-velden | een navolgend stuk bevat nooit nieuwe feiten | A1, A2, A10, B10 |
| UC17 Publieke schade vaststellen | beschrijft de publieke schade in een maatregelendossier | neemt gegevens uit de feiten over | feiten mogen uit meerdere handhavingsdossiers komen | — |
| UC18 Beslissing over publieke schade opmaken | kiest de soort beslissing en het instrument, formuleert de maatregelen | vult de standaardwaarden van het instrument in | maatregelen staan altijd in een eigen beslissing; bij een beveiligingsbeslissing de vraag *bekrachtiging nodig?* | — |
| UC19 Herstelbeslissing nemen | registreert verweer en hoorzitting, neemt de herstelbeslissing | maakt een hersteldossier per adressant | — | — |

## 4. Documentketen

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC20 Bestuursdocument nalezen | een HHM van de dienst keurt goed of stuurt terug | plaatst het document in de werkvoorraad van de HHM's; toont de wettelijke uiterste datum | — | A8 |
| UC21 Bestuursdocument ondertekenen | TH1 (of TH2) en waar nodig een HHM uit de ondertekengroep ondertekenen; bij een storing zelf ondertekenen en opladen | bepaalt de ondertekenaars uit de soort; controleert bij de noodprocedure handtekening en inhoud | gekwalificeerde handtekening ook waar ze niet verplicht is; Digitaal Ondertekenen in plaats van de Handtekenmap | A8 |
| UC22 Opladen in het VHP | — | registreert dossier, feiten, rollen, belanghebbenden, locaties, rechtsgrond en stuk in het VHP; zet een beslissing klaar om uitvoerbaar te waarmerken; maakt een taak bij een fout | zoekt eerst een bestaand dossier | — |
| UC23 Kennisgeving | vinkt voorgestelde ontvangers uit of voegt er toe; controleert adres en verzendoptie | stelt ontvangers en verzendoptie voor uit de soort; verstuurt via het VHP en volgt per ontvanger op | ook externe entiteiten via het VHP | A9, A10, C11 |

## 5. Opvolging en afsluiting

| Use case | Wat de gebruiker doet | Wat de applicatie doet | Afwijking van de userflow | Beslispunten |
|---|---|---|---|---|
| UC24 Termijnen bewaken | — | bepaalt de datum van kennisgeving, berekent einddatums, toont naderende termijnen, maakt opvolgtaken, bewaakt verval en verjaring | — | A3, A11, B12, B15, B17, C11 |
| UC25 Melding van uitvoering registreren | registreert de melding en de bewijsstukken | maakt een opvolgtaak | — | B13 |
| UC26 Vervolgstap registreren | registreert attest, verlenging, beroep of opheffing; bezorgt een niet uitgevoerde beslissing aan de gerechtsdeurwaarder | geeft de vervolgstap door aan het VHP | — | A15, C8 |
| UC27 VHP-notificatie verwerken | — | leest beslissingen, kennisgevingen en overdrachten van anderen in, ook de beslissing van het parket (met een taak voor de behandelaar van het dossier) | — | C12 |
| UC28 Handhavingsdossier afsluiten | de behandelaar bevestigt of sluit manueel, met een reden; de HHM kan heropenen, met een reden | stelt de afsluiting voor als alle feiten afgehandeld zijn | — | A3 |
| UC29 Overdracht evalueren en bekrachtigen | aanvaardt of weigert een overdracht; bekrachtigt een overgedragen of een eigen beveiligingsbeslissing die hem werd toegewezen | toont de termijn van veertien dagen, signaleert op dag 10, toont *mogelijk vervallen* na dag 14 | — | — |
| UC32 Handhavingsverzoek behandelen | toetst de ontvankelijkheid, laat een controle plannen, kiest de feiten; maakt de beslissing op handhavingsverzoek op, of wijst ze toe aan een bevoegde collega; draagt over als een andere herstelinstantie bevoegd is | toont de uiterste beslisdatum (60 dagen); maakt het maatregelendossier met het verzoek als stuk | nieuw: niet in de userflows; uit de e-learning van het VHP (15/12/2026) | C7 |
| UC30 Externe beslissing registreren | registreert een dagvaarding, vonnis, beroep of akte van een ander, of een beslissing van het parket die per mail of post binnenkwam, en beoordeelt die meteen | kijkt eerst na of het al in het VHP staat; koppelt een beslissing van het parket later aan de versie in het VHP | — | C12 |
| UC31 Handhavingsdossiers uit het VHP inlezen (voorstel) | — | leest vanaf release 0 alle dossiers van onze entiteit in en houdt ze bij, ook na de uitrol; leidt de provincie af uit de locatie van de feiten; koppelt op INSZ (zodra toegelaten) of op de VHP-id van de belanghebbende, nooit op naam; maakt geen taken | nieuw (11/12/2026) | A16, A17, C9, A10 |

## 6. Ondersteunend

| Use case | Wat de gebruiker doet | Beslispunten |
|---|---|---|
| UC91 Notitie maken | legt op elk moment een notitie vast, zonder het werk te verliezen | — |
| UC92 Taak registreren | maakt een taak met deadline en prioriteit | — |
| UC93 Taak afhandelen | voert een taak uit of sluit ze af | — |
| UC94 Werkvoorraad opvolgen | ziet wat moet gebeuren, voor zichzelf of het team | A3, B14 |
| UC95 Stuk opladen en beheren (voorstel) | laadt stukken en foto's op, ordent ze en koppelt ze aan waar ze over gaan | A16 |
| UC96 Handhavingsdossiers raadplegen (voorstel) | zoekt en filtert alle dossiers, ook per provincie, en leest ze; de raadpleging van een dossier of stuk wordt gelogd (voorstel aan de functionaris voor gegevensbescherming) | A16, A17 |

## 7. Beheer en rapportering (voorstel)

| Use case | Wat de gebruiker doet | Beslispunten |
|---|---|---|
| UC81 Sjabloon beheren | laadt sjablonen op, test ze en activeert een versie met een ingangsdatum | B7, A16 |
| UC82 Inspectieformulier per inspectietype beheren | legt per inspectietype het formulier van UC07 vast | B7, A16 |
| UC83 Keuzelijsten beheren | houdt de eigen keuzelijsten van de applicatie bij | B7, A16 |
| UC84 Controleplan en programma's beheren (later) | houdt het controleplan (GPBV), het inspectieplan (Seveso) en de programma's bij; haalt de risicoklasse per exploitatie op uit het departement (twee lijsten: GPBV en Seveso); de applicatie stelt de routinematige controles voor | A11, A16 |
| UC71 Kerncijfers raadplegen | de HHM bekijkt kerncijfers over het toezicht in het datalake | B14, A16 |

## Niet na te gaan

De lijst van 28 instrumenten van de business is niet in het project opgenomen. Van de instrumenten 1
tot 3, 11, 18 en 27 is daardoor niet na te gaan of een use case ze dekt; de andere staan in de
[thesaurus](https://milieuinfo.github.io/inspectie/begrippen/) en in UC18, UC19, UC26 en UC29.
