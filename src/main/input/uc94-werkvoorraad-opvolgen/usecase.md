# UC94 — Werkvoorraad en dossiers opvolgen

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder, handhavingsmanager (HHM) |
| Andere actoren | — |
| Trigger | de gebruiker opent de applicatie of wil weten wat er openstaat |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** het overzicht van waaruit de andere use cases starten; verandert de
toestand van de keten niet.

## Doel

Op één plaats zien wat de gebruiker (of zijn team) moet doen en waar dossiers staan, zodat niets blijft
liggen.

## Begintoestand

Elke toestand.

## Hoofdscenario

1. Het systeem toont de werkvoorraad van de gebruiker:
   - eigen taken en teamtaken, volgens deadline en prioriteit;
   - **termijnen** die bijna vervallen of vervallen zijn (UC24);
   - **mislukte kennisgevingen** en **mislukte opladingen** (UC22, UC23);
   - controles die nog **open** staan of op **analyseresultaten** wachten;
   - bestuursdocumenten om **na te lezen** of te **ondertekenen** (HHM, TH1);
   - **voorstellen tot afsluiten** van een handhavingsdossier, te bevestigen door de behandelaar van het
     dossier (UC28);
   - **dossiers waarvan alle feiten afgehandeld lijken** (kandidaat voor manueel afsluiten door de
     behandelaar, UC28);
   - voor de HHM: **meldingen** van gesloten dossiers (UC28).
2. De gebruiker filtert (eigen of team, provincie, inspectietype, termijn) en kiest een item.
3. Het systeem opent de use case die bij het item hoort.
4. Per **stamdossier** kan de gebruiker de historiek bekijken: aanleidingen, controles, controleverslagen,
   handhavingsdossiers en hun status, openstaande actiepunten.

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossiers** (UC31) staan niet in de werkvoorraad, tenzij iemand er in DBS een stap op
  zette; alle dossiers opzoeken gebeurt in UC96 (afspraak 11/12/2026).
- **HHM**: ziet de werkvoorraad van het team en kan taken herverdelen (UC93).

## Eindtoestanden

Ongewijzigd.

## Gegevens

Leest: taken, termijnen, controles, bestuursdocumenten, kennisgevingen, handhavingsdossiers,
stamdossier. Bewaart niets eigens.

## Regelgeving

Geen.

## VHP

Leest de status van kennisgevingen en dossiers (VHP-id's); de historiek van eerdere schendingen per
belanghebbende of locatie komt uit de recidive-module (opzoeken, niet bewaren).

## Bron

Afspraak 9/12/2026 (opvolging van dossiers en taken).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A3, B14.
