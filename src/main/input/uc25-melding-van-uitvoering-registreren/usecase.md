---
begin: [T19]
eind: [T22]
---

# UC25 — Melding van uitvoering registreren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | overtreder of adressant (meldt) |
| Trigger | de overtreder meldt dat hij de maatregelen of actiepunten heeft uitgevoerd, met bewijs |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De melding en de bewijsstukken vastleggen bij de juiste actiepunten, zodat de toezichthouder de
uitvoering kan controleren.

## Begintoestand

**T19 kennisgeving geslaagd**: er lopen actiepunten met een termijn.

## Hoofdscenario

1. De toezichthouder zoekt het stamdossier of handhavingsdossier en de openstaande actiepunten.
2. Hij registreert de **melding**: datum, melder, omschrijving, en koppelt de **bewijsstukken**.
3. Hij koppelt de melding aan een of meer actiepunten (status *uitvoering gemeld*).
4. Het systeem maakt een opvolgtaak om de uitvoering te controleren (UC24).

## Alternatieve en uitzonderingsscenario's

- **Melding bij een VHP-beslissing**: optioneel als vervolgstap *melding van uitvoering* naar het VHP
  (UC26); geen verplichte stap.
- **De bewijsstukken volstaan**: de toezichthouder kan meteen een administratieve controle starten (UC05),
  de bewijsstukken koppelen (UC06) en het actiepunt afsluiten via een vaststelling (UC09).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T22 uitvoering gemeld** | UC24 (opvolgtaak) → UC02 of UC05 (administratieve controle) |

## Gegevens

Melding van uitvoering (datum, melder, omschrijving), bewijsstukken, actiepunten.

## Regelgeving

Kaderdecreet, art. 49, laatste lid (de aangemaande overtreder meldt de uitvoering en levert bewijs) en
art. 72 (melding aan de toezichthouder of herstelinstantie, die controleert en het resultaat meedeelt).

## VHP

Optioneel: vervolgstap `MELDING_VAN_UITVOERING` bij een beslissing (UC26). Zie `analyse/beslisdocument.md`, deel E.

## Bron

Afspraak 9/12/2026; niet in de userflows.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B13.
