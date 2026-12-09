# UC28 — Handhavingsdossier afsluiten

| | |
|---|---|
| Context | systeem (automatisch) + kantoor (manueel) |
| Primaire actor | DBS; handhavingsmanager (HHM) bij manueel afsluiten |
| Andere actoren | toezichthouder |
| Trigger | alle feiten van het dossier zijn afgehandeld, of de HHM beslist het dossier te sluiten |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een handhavingsdossier sluiten zodra alle feiten erin afgehandeld zijn, zodat dossiers niet eindeloos
groeien. Dit is het **einde van de keten**.

## Begintoestand

**T25 feit afgehandeld** voor het laatste feit van het dossier (herstel nagegaan, definitieve beslissing
of sepot), of een manuele beslissing van de HHM.

## Hoofdscenario (automatisch)

1. Het systeem stelt vast dat **elk vastgesteld feit** in het dossier afgehandeld is.
2. Het systeem controleert dat er geen actiepunt, termijn of kennisgeving meer open staat.
3. Het systeem **sluit het dossier** en meldt dat aan de toezichthouder en de HHM.

## Alternatieve en uitzonderingsscenario's

- **Manueel afsluiten**: niet over elk feit is een beslissing terug te vinden (beslissingen van het
  parket staan nu nog niet in het VHP). De HHM sluit het dossier manueel af, met een **verplichte
  reden**. De werkvoorraad (UC94) toont dossiers die daarvoor in aanmerking komen.
- **Nog open actiepunten**: bij manueel afsluiten toont het systeem ze; de HHM bevestigt dat ze
  vervallen.
- **Niet heropenen**: een gesloten dossier gaat niet meer open. Nieuwe feiten openen een nieuw dossier;
  het stamdossier houdt de historiek bij.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T26 handhavingsdossier gesloten** | — (einde) |

## Gegevens

Status van het handhavingsdossier, datum en wijze van afsluiten (automatisch of manueel), reden, wie.

## Regelgeving

Geen specifieke bepaling. De afspraak volgt de beslissing van 3/12/2026: een handhavingsdossier eindigt
wanneer de vastgestelde feiten erin afgehandeld zijn.

## VHP

Het afsluiten is een eigen status. De API (R115) heeft geen veld om een handhavingsdossier te sluiten
(`PostHandhavingsdossierDto` en `PutHandhavingsdossierDto` hebben alleen interne nummers en een
dossierverantwoordelijke).

## Bron

`vhp-afstemming.md` §1 en §5, vraag 1; afspraken van 9/12/2026 (automatisch en manueel).

## Open vragen

<!-- TODO: moet de HHM een automatisch gesloten dossier kunnen terugdraaien als het systeem zich vergiste? Afgesproken is "niet heropenen". -->
