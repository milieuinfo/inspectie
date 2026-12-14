---
begin: [T10]
eind: [T11]
---

# UC11 — Analyseresultaten verwerken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TOBE, labo |
| Trigger | het analyseverslag van het labo komt binnen (nu per mail; later mogelijk gestructureerd uit TOBE) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De analyseresultaten van een monster aan de controle koppelen en toetsen aan de norm, zodat de
toezichthouder kan beslissen of er een vaststelling volgt.

## Begintoestand

**T10 wacht op analyseresultaten**: de controle is open, er is een monsternamenummer.

## Hoofdscenario

1. De toezichthouder (of het systeem, als TOBE de resultaten aanlevert) zoekt de controle op het
   **monsternamenummer** of het **emissiepunt**.
2. Hij registreert of laadt de **analyseresultaten**: parameter, waarde, eenheid, met de
   rapportagegrens ("< X").
3. Het systeem **toetst** de resultaten aan de normen van de vergunning of VLAREM, en berekent
   afgeleide waarden.
4. De toezichthouder bekijkt de toetsing en koppelt het analyseverslag als stuk.
5. Het systeem sluit de opvolgtaak "analyseverslag" af.

## Alternatieve en uitzonderingsscenario's

- **Zonder koppeling met TOBE** (tot de koppeling er is, releaseplan V19): de toezichthouder zoekt de
  controle op het monsternamenummer, koppelt het analyseverslag uit TOBE als stuk en beoordeelt de
  resultaten zelf; DBS registreert geen resultaten en toetst niet (stappen 2 en 3 vervallen).
- **3a. Overschrijding**: de toezichthouder registreert een vaststelling (UC09) met het analyseverslag als
  stuk en het overschreden voorschrift als rechtsbrononderdeel.
- **1a. Resultaten blijven uit**: de opvolgtaak verschijnt in de werkvoorraad (UC24, UC94).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T11 analyseresultaten getoetst** | UC09 vaststelling registreren, UC12 controle afsluiten |

## Gegevens

Analyseresultaten (parameter, waarde of interval, eenheid), toetsing (norm, overschreden ja/nee),
analyseverslag (stuk). Parameters en eenheden uit CSOR (later datavoorbeeld, R3).

## Regelgeving

- Kaderdecreet, art. 15, §1, 2° (analyses laten uitvoeren).
- VLAREM II (lozingsnormen; zelfcontrole art. 4.2.5.3.1) en de bijzondere voorwaarden van de
  omgevingsvergunning.

## VHP

Niet naar het VHP. De resultaten gaan als themagegevens of bijlage mee in een pv (UC16: "inspectiecode
bevat analyseopdracht? → haal analyseresultaten op").

## Bron

Userflow *controle registreren*: "TOBE → registreer analyseresultaten en toetsing → registreer
vaststellingen"; userflow *voorbereiding*: "tenzij TOBE in toekomst analysedata gestructureerd pusht
(nu mail)".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B8.
