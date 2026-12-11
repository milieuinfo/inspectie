---
begin: [T01, T21, T22]
eind: [T02]
---

# UC02 — Controle plannen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TH2 (eventueel extern) |
| Trigger | een open taak voor een controle (uit een aanleiding of een opvolgtaak) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een controle inplannen: wanneer, waar, door wie, bij welk stamdossier en voor welke inspectietypes.

## Begintoestand

- **T01 aanleiding geregistreerd**, of
- **T21 termijn verstreken** / **T22 uitvoering gemeld**: een opvolgtaak uit UC24 (opvolgcontrole van
  actiepunten).

## Hoofdscenario

1. De toezichthouder opent de taak en kiest *plan controle*.
2. Hij **koppelt het stamdossier** (standaard dat van de taak).
3. Hij kiest de soort controle: **terreincontrole** (bedrijfsbezoek) of **administratieve controle**
   (incl. het nakijken van de zelfcontrole van de exploitant).
4. Hij selecteert **dag, locatie, toezichthouder 1 en 2** (TH2 kan een externe toezichthouder zijn) en
   geeft een korte omschrijving.
5. Hij selecteert de **inspectietypes** (thema's). Standaard: die van de aanleiding of de vorige
   controle.
6. Bij een opvolgcontrole koppelt het systeem de **openstaande actiepunten** die opgevolgd moeten worden.
7. Het systeem registreert de controle als gepland en koppelt ze aan de taak.

## Alternatieve en uitzonderingsscenario's

- **Actiepunten van vóór DBS**: er wordt niets gemigreerd (beslisdocument, A18). DBS stelt alleen
  actiepunten voor uit controles in DBS; oudere staan in de huidige systemen, of als feit in het VHP
  (UC96).
- **4a. Meerdere locaties** (bv. een geurroute): de toezichthouder geeft meerdere locaties of een route op
  een kaart.
- **5a. Ketentoezicht of erkenningen**: de controle wordt aan meerdere belanghebbenden gekoppeld
  (verschillende stamdossiers). Zie UC09 en UC16 voor de scheiding tussen belanghebbenden.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T02 controle gepland** | UC03 controle voorbereiden (optioneel), UC05 terreincontrole starten, UC06 administratieve controle starten |

## Gegevens

Controle (soort, geplande dag, korte omschrijving), toezichthouders, stamdossier, locatie(s),
inspectietypes, gekoppelde actiepunten, taak.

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

In het [beslisdocument](../../../../analyse/beslisdocument.md): B2.
