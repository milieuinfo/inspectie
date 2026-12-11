---
begin: [T05, T06, T07, T08]
eind: [T09, T10]
---

# UC10 — Terreinwerk beëindigen

| | |
|---|---|
| Context | **terrein** |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | — |
| Trigger | de toezichthouder verlaat de locatie |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bedrijfsbezoek beëindigen zonder de controle af te sluiten: verdere vaststellingen en de
analyseresultaten kunnen nog op kantoor volgen.

## Begintoestand

Controle van soort *terrein*, open: T05, T06, T07 of T08.

## Hoofdscenario

1. De toezichthouder kiest *einde controle op terrein*.
2. Het systeem toont de inspectietypes die nog niet behandeld zijn en de vaststellingen zonder oordeel
   of rechtsbrononderdeel (ter info, niet blokkerend).
3. Het systeem registreert de **eindtijd** (standaard nu; overgeslagen als ze al ingevuld was).
4. Het systeem bepaalt de toestand: loopt er een analyse (T07), dan *wacht op analyseresultaten*.

## Alternatieve en uitzonderingsscenario's

- **4a. Geen analyse, alles volledig**: de toezichthouder kan meteen doorgaan naar UC12 (controle
  afsluiten), ook nog op het terrein.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T09 terreinwerk beëindigd** | UC09 vaststelling registreren (kantoor), UC12 controle afsluiten |
| **T10 wacht op analyseresultaten** | UC11 analyseresultaten verwerken (bewaakt door UC24) |

## Gegevens

Eindtijd van het terreinbezoek, status van de controle.

## Regelgeving

Geen specifieke bepaling.

## VHP

Niet naar het VHP.

## Bron

Userflow *controle registreren*: "Registreer eindtijd → Einde controle op terrein" (default = nu). Dat
de controle open blijft voor de analyseresultaten, is een afspraak van 9/12/2026.

## Open vragen

Geen.
