# UC84 — Controleplan en programma's voor routinematige controles beheren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouders die het plan en de programma's opstellen (GPBV, Seveso) |
| Andere actoren | HHM, toezichthouder (TH1) die de routinematige controles uitvoert |
| Trigger | een nieuw of herzien controleplan, inspectieplan of programma; een gewijzigde risicoklasse van een exploitatie in de bron van het departement |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Doel voor later (15/12/2026, beslisdocument A11).** Beheer, buiten de keten: verandert geen
toestand. Tot deze use case opgeleverd is, worden het controleplan, het inspectieplan en de programma's
buiten de applicatie opgemaakt, en verwijst een aanleiding *volgens planning* ernaar (UC01).

## Doel

Het controleplan voor GPBV-installaties, het inspectieplan voor Seveso-inrichtingen en de programma's
voor routinematige controles die eruit volgen, in de applicatie bijhouden, zodat de applicatie de
routinematige controles kan voorstellen en nagaan of de wettelijke bezoekfrequentie gehaald wordt.

## Begintoestand

Geen.

## Hoofdscenario

1. De toezichthouder maakt een nieuwe versie van een **controleplan** (GPBV) of **inspectieplan**
   (Seveso), met de elementen die de regelgeving opsomt: de beoordeling van de relevante milieuaspecten
   of veiligheidskwesties, het geografische gebied, het register of de lijst van de installaties of
   inrichtingen, en de procedures voor routinematige en niet-routinematige controles; voor Seveso ook de
   groepen met mogelijke domino-effecten en de inrichtingen met specifieke externe risico's.
2. Het systeem haalt per exploitatie de **risicoklasse** op uit het departement, met een
   geldigheidsperiode, in twee lijsten: GPBV (systematische evaluatie van de milieurisico's) en Seveso
   (systematische beoordeling van de gevaren). DBS houdt er geen eigen lijst van bij (beslisdocument,
   A11; V28).
3. Hij stelt een **programma voor routinematige controles** op: per type installatie of risicoklasse de
   frequentie van de bezoeken ter plaatse (voor GPBV ten hoogste een jaar bij de grootste en drie jaar
   bij de kleinste risico's), en voor Seveso ook de aard van de controles, de methodiek en de belaste
   inspectiediensten.
4. Hij activeert de versie, met een ingangsdatum; de vorige versie blijft bewaard.
5. Het systeem berekent per exploitatie de uiterste datum van het volgende routinebezoek en maakt
   tijdig een aanleiding *volgens planning* met een taak (UC01, UC92).

## Alternatieve en uitzonderingsscenario's

- **BBT-conclusies bekendgemaakt** over de hoofdactiviteit van een GPBV-installatie: het systeem maakt
  een taak om binnen vier jaar te controleren of de installatie eraan voldoet.
- **Ernstige schending** of **belangrijk geval van niet-naleving** vastgesteld: de opvolgtaak voor het
  bezoek binnen zes maanden komt uit UC24, niet uit het programma.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Controleplan, inspectieplan (versie, geldigheid, gebied, installaties of inrichtingen), programma voor
routinematige controles (frequentie per type of risicoklasse), risicoklasse per exploitatie
(waarde, geldigheidsperiode), datum van de laatste en de volgende routinematige controle.

## Regelgeving

- Omgevingshandhavingsbesluit, bijlage 5, art. 3 (controleplan), art. 4 (programma's, frequentie,
  ernstige schending, BBT-conclusies) en art. 5 (systematische evaluatie van de milieurisico's).
- Samenwerkingsakkoord van 16 februari 2016 (Seveso), art. 33, §2 (inspectieplan), §3 en §4
  (programma's, frequentie, systematische beoordeling van de gevaren) en §8 (aanvullende controle).

## VHP

Geen.

## Bron

Beslisdocument A11 (15/12/2026): de begrippen komen uit de regelgeving; het doel is het plan en de
programma's later in de applicatie te beheren. Risicoklassen uit het departement, in twee lijsten
(16/12/2026).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A11 (welke bron in het departement
en hoe ophalen, uitgesteld tot deze use case), A16.
