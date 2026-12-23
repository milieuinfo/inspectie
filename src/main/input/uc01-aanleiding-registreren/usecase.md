---
begin: []
eind: [T01]
start: true
---

# UC01 — Aanleiding registreren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | HHM (wijst toe) |
| Trigger | een klacht, melding, incident of handhavingsverzoek komt binnen, een controle staat op de jaarplanning, of een eerder vastgestelde schending moet opgevolgd worden |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Vastleggen *waarom* er toezicht moet komen, gekoppeld aan het juiste stamdossier, zodat er een taak
ontstaat waaruit een controle gepland kan worden.

## Begintoestand

Geen: dit is het begin van de keten. Het stamdossier van de exploitant kan al bestaan of niet.

## Hoofdscenario

1. De toezichthouder kiest het soort aanleiding: **volgens planning** (op basis van voorgeschiedenis,
   of van een programma voor risicogebaseerd handhaven, dat later in de applicatie komt: UC84),
   **hercontrole** (nagaan of een eerder vastgestelde schending verholpen is), **klacht**, **melding**,
   **incident** of **handhavingsverzoek** (zie *1a*). Of de controle die eruit volgt routinematig (proactief) of
   niet-routinematig (reactief) is, leidt het systeem later af uit de aanleidingen van de controle.
2. Hij zoekt het **stamdossier** op rechtspersoon (ondernemingsnummer), natuurlijke persoon of
   perceel. Bestaat het niet, dan maakt hij het aan (zie *alternatieven*).
3. Hij registreert de gegevens van de aanleiding: datum van ontvangst, omschrijving, melder of klager
   (persoon of organisatie), locatie, eventuele stukken (mail, foto). De klager blijft bij de aanleiding
   en gaat niet naar het VHP; is hij zelf bij een feit betrokken, dan wordt hij daar belanghebbende met
   die rol en hoedanigheid (beslisdocument, A5).
4. Hij duidt de inspectietypes aan die vermoedelijk nodig zijn (optioneel).
5. Het systeem maakt een **taak** (UC92) aan de aanleiding en, als dat er is, het stamdossier, met deadline en
   prioriteit, toegewezen aan een toezichthouder.

## Alternatieve en uitzonderingsscenario's

- **1a. Handhavingsverzoek** (Kaderdecreet, art. 96): het komt met een beveiligde zending binnen
  (Omgevingshandhavingsbesluit, art. 13, §1). De toezichthouder registreert ook de datum van
  kennisgeving van het verzoek en de verzoeker. Onze dienst is herstelinstantie (beslisdocument, A14):
  het systeem legt de uiterste beslisdatum vast, 60 dagen na de kennisgeving (Omgevingshandhavingsbesluit,
  art. 13, §3), en UC24 bewaakt ze; de beslissing over de ontvankelijkheid en de inwilliging is een
  beslissing over publieke schade (UC18). Is een andere herstelinstantie bevoegd, dan stuurt de
  toezichthouder het verzoek door (UC32, 2a).
  Het verdere verloop, tot de beslissing, is UC32.
- **2a. Geen stamdossier**: bv. een lozing zonder vergunning of een natuurlijke persoon. De
  toezichthouder maakt een nieuw stamdossier voor de rechtspersoon, natuurlijke persoon of het perceel.
- **2b. Bron onbekend** (bv. een geurklacht zonder gekende bron): de aanleiding wordt zonder
  stamdossier geregistreerd en later gekoppeld (beslisdocument, D8).
- **3a. Aanleiding over een lopend dossier**: de aanleiding wordt gekoppeld aan het stamdossier; ze
  wordt *geen* deel van een bestaand handhavingsdossier. Of een vaststelling die eruit volgt een nieuw
  feit is of bij een feit hoort dat blijft duren, beslist de toezichthouder bij de vaststelling (UC09).
- **5a. Geen controle nodig** (bv. onterechte klacht): de taak wordt meteen afgehandeld (UC93) met een
  reden; de keten stopt.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T01 aanleiding geregistreerd** (met open taak) | UC02 controle plannen; bij een handhavingsverzoek UC32 |

## Gegevens

Aanleiding (soort, datum, omschrijving; bij een handhavingsverzoek de datum van kennisgeving en de uiterste beslisdatum), stamdossier, klager of melder (persoon of organisatie; niet naar het VHP), locatie, stuk, taak.

## Regelgeving

- Kaderdecreet Vlaamse Handhaving, art. 96: *handhavingsverzoek* door derden die rechtstreeks in hun
  belangen geraakt worden. Een handhavingsverzoek is een soort aanleiding (beslisdocument, A6); de
  beslissing erop is een beslissing over publieke schade (UC18).
- Omgevingshandhavingsbesluit, art. 13, §3: de beslissing over een handhavingsverzoek bereikt de
  verzoeker uiterlijk 60 dagen na de kennisgeving van het verzoek.
- Omgevingshandhavingsbesluit, bijlage 5: controleplan voor GPBV-installaties (routinematige controle, aanleiding volgens planning).

## VHP

Niet naar het VHP: de aanleiding is een eigen proces (`vhp-afstemming.md` §3).

## Bron

Userflow *voorbereiding controle*: "selecteer op basis van voorgeschiedenis / op basis van planning /
op basis van klacht/melding". De flow begint bij *Plan controle*; de aanleiding als aparte use case is
een afspraak van 9/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A4, B1.
