---
begin: [T01, T21, T22]
eind: [T02]
start: true
---

# UC02 — Controle plannen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TH2 (eventueel extern) |
| Trigger | een open taak voor een controle (uit een aanleiding of een opvolgtaak), of eigen initiatief van de toezichthouder |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een controle inplannen: wanneer, waar, door wie, bij welk stamdossier en voor welke inspectietypes.

## Begintoestand

- **T01 aanleiding geregistreerd**, of
- **T21 termijn verstreken** / **T22 uitvoering gemeld**: een opvolgtaak uit UC24 (opvolgcontrole van
  actiepunten), of
- **geen**: de toezichthouder plant op eigen initiatief, zonder taak (zie 1a).

## Hoofdscenario

1. De toezichthouder opent de taak en kiest *plan controle*.
2. Hij **koppelt het stamdossier** (standaard dat van de taak).
3. Hij kiest de soort controle: **terreincontrole** (bedrijfsbezoek) of **administratieve controle**
   (volledig op kantoor, alleen op basis van stukken en gegevens). De toezichthouder weet bij het
   plannen of hij op het terrein gaat; de soort ligt hier vast en wordt bij het starten overgenomen
   (UC05).
4. Hij selecteert **dag, locatie, toezichthouder 1 en 2** (TH2 kan een externe toezichthouder zijn) en
   geeft een korte omschrijving.
5. Hij selecteert de **inspectietypes** (thema's). Standaard: die van de aanleiding of de vorige
   controle.
6. Bij een opvolgcontrole koppelt het systeem de **openstaande actiepunten** die opgevolgd moeten worden.
7. Het systeem registreert de controle als gepland en koppelt ze aan de taak, als die er is.

## Alternatieve en uitzonderingsscenario's

- **1a. Zonder taak**: de toezichthouder kiest *nieuwe controle*. Er is niets voorgevuld: hij kiest
  het stamdossier zelf (stap 2) en selecteert de inspectietypes zonder standaard (stap 5).
- **Actiepunten van vóór DBS**: er wordt bij de start niets gemigreerd; een eventuele migratie komt
  helemaal op het einde van het project (beslisdocument, A18). DBS stelt alleen
  actiepunten voor uit controles in DBS; oudere staan in de huidige systemen, of als feit in het VHP
  (UC96).
- **3a. Ketentoezichtactie plannen**: de toezichthouder plant geen controle maar een
  **ketentoezichtactie** (werknaam, beslisdocument B22): dag, locatie, toezichthouders en
  inspectietypes, zonder stamdossier. De transporten zijn nog niet gekend; ter plaatse wordt elk
  transport een eigen terreincontrole die deze gegevens overneemt (UC05, hoofdscenario B).
- **5a. Erkenningen**: bij een controle van een erkenning kunnen meerdere belanghebbenden op dezelfde
  locatie gecontroleerd worden (verschillende stamdossiers), meestal met een relatie tussen hen (bv.
  opdrachtgever en uitvoerder), soms zonder. De controle wordt aan al die belanghebbenden gekoppeld.
  Zie UC09 en UC16 voor de scheiding tussen belanghebbenden.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T02 controle gepland** | UC03 controle voorbereiden (optioneel), UC06 informatie opvragen (optioneel), UC05 controle starten |
| ketentoezichtactie gepland (3a) | UC05 controle starten, hoofdscenario B (per transport) |

## Gegevens

Controle (soort, geplande dag, korte omschrijving), toezichthouders, stamdossier, locatie,
inspectietypes, gekoppelde actiepunten, taak (optioneel: nul of één per controle).
Ketentoezichtactie (dag, locatie, toezichthouders, inspectietypes).

## Regelgeving

- Kaderdecreet, art. 8: de toezichthouder en zijn bevoegdheid.
- Omgevingshandhavingsbesluit, bijlage 5, hoofdstuk 1: routinematige en niet-routinematige controles
  van GPBV-installaties.

## VHP

Niet naar het VHP (eigen proces).

## Bron

Userflow *voorbereiding controle*: "Plan controle → koppel stamdossier → selecteer dag, locatie,
toezichthouder en 2de toezichthouder (evt. externe TH), korte omschrijving".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B2, B18, B22.
