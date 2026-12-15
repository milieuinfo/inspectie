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

Het terreinbezoek beëindigen zonder de controle af te sluiten: verdere vaststellingen, opgevraagde
informatie en de analyseresultaten kunnen nog op kantoor volgen, en een volgend terreinbezoek bij
dezelfde controle blijft mogelijk (UC05, 1c). Het terreinbezoek is een deel van de terreincontrole,
met een eigen begin en einde (beslisdocument, B19).

## Begintoestand

Controle van soort *terrein*, open: T05, T06, T07 of T08.

## Hoofdscenario

1. De toezichthouder kiest *einde controle op terrein*.
2. Het systeem toont de inspectietypes die nog niet behandeld zijn, de vaststellingen zonder oordeel
   en de vastgestelde feiten zonder rechtsbrononderdeel (ter info, niet blokkerend).
3. Het systeem registreert het **einde van het terreinbezoek** (standaard nu; overgeslagen als het al
   ingevuld was). Het einde van de controle zelf volgt bij het afsluiten (UC12).
4. Het systeem bepaalt de toestand: loopt er een analyse (T07), dan *wacht op analyseresultaten*.

## Alternatieve en uitzonderingsscenario's

- **4a. Geen analyse, alles volledig**: de toezichthouder kan meteen doorgaan naar UC12 (controle
  afsluiten), ook nog op het terrein.
- **1a. Automatisch bij ketentoezicht**: bij een ketentoezichtactie (UC05, hoofdscenario B) kiest de
  toezichthouder niet zelf *einde controle op terrein*. Het systeem beëindigt het terreinbezoek van
  een transport wanneer hij *volgend transport* kiest (eindtijd = start van het volgende transport),
  en het laatste bij *actie beëindigen*. Stappen 2–4 gelden; het overzicht van stap 2 verschijnt niet
  tussen twee transporten, maar wel in de werkvoorraad voor de verwerking op kantoor.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T09 terreinwerk beëindigd** | UC09 vaststelling registreren (kantoor), UC06 informatie opvragen, UC05 volgend terreinbezoek, UC12 controle afsluiten |
| **T10 wacht op analyseresultaten** | UC11 analyseresultaten verwerken (bewaakt door UC24) |

## Gegevens

Terreinbezoek (einde), status van de controle.

## Regelgeving

Geen specifieke bepaling.

## VHP

Niet naar het VHP.

## Bron

Userflow *controle registreren*: "Registreer eindtijd → Einde controle op terrein" (default = nu). Dat
de controle open blijft voor de analyseresultaten, is een afspraak van 9/12/2026.

## Open vragen

Geen.
