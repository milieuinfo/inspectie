# UC01 — Aanleiding registreren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | HHM (wijst toe) |
| Trigger | een klacht, melding of incident komt binnen, of een controle staat op de jaarplanning |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Vastleggen *waarom* er toezicht moet komen, gekoppeld aan het juiste stamdossier, zodat er een taak
ontstaat waaruit een controle gepland kan worden.

## Begintoestand

Geen: dit is het begin van de keten. Het stamdossier van de exploitant kan al bestaan of niet.

## Hoofdscenario

1. De toezichthouder kiest het soort aanleiding: **proactief** (volgens planning, op basis van
   voorgeschiedenis) of **reactief** (klacht, melding, incident).
2. Hij zoekt het **stamdossier** op rechtspersoon (ondernemingsnummer), natuurlijke persoon of
   perceel. Bestaat het niet, dan maakt hij het aan (zie *alternatieven*).
3. Hij registreert de gegevens van de aanleiding: datum van ontvangst, omschrijving, melder of klager
   (als belanghebbende met hoedanigheid *klager*), locatie, eventuele stukken (mail, foto).
4. Hij duidt de inspectietypes aan die vermoedelijk nodig zijn (optioneel).
5. Het systeem maakt een **taak** (UC92) aan het stamdossier en de aanleiding, met deadline en
   prioriteit, toegewezen aan een toezichthouder.

## Alternatieve en uitzonderingsscenario's

- **2a. Geen stamdossier**: bv. een lozing zonder vergunning of een natuurlijke persoon. De
  toezichthouder maakt een nieuw stamdossier voor de rechtspersoon, natuurlijke persoon of het perceel.
- **3a. Aanleiding over een lopend dossier**: de aanleiding wordt gekoppeld aan het stamdossier; ze
  wordt *geen* deel van een bestaand handhavingsdossier (nieuwe feiten openen altijd een nieuw dossier).
- **5a. Geen controle nodig** (bv. onterechte klacht): de taak wordt meteen afgehandeld (UC93) met een
  reden; de keten stopt.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T01 aanleiding geregistreerd** (met open taak) | UC02 controle plannen |

## Gegevens

Aanleiding (soort, datum, omschrijving), stamdossier, belanghebbende (klager), locatie, stuk, taak.

## Regelgeving

- Kaderdecreet Vlaamse Handhaving, art. 96: *handhavingsverzoek* door derden die rechtstreeks in hun
  belangen geraakt worden. Een handhavingsverzoek is een bijzondere aanleiding; de beslissing erop
  is een beslissing over publieke schade (UC18).
- Omgevingshandhavingsbesluit, bijlage 5: controleplan voor GPBV-installaties (proactieve aanleiding).

## VHP

Niet naar het VHP: de aanleiding is een eigen proces (`vhp-afstemming.md` §3).

## Bron

Userflow *voorbereiding controle*: "selecteer op basis van voorgeschiedenis / op basis van planning /
op basis van klacht/melding". De flow begint bij *Plan controle*; de aanleiding als aparte use case is
een afspraak van 9/12/2026.

## Open vragen

<!-- TODO: welke soorten aanleiding kent de business precies (lijst), en komen klachten ook binnen via een extern meldpunt dat we moeten koppelen? -->
