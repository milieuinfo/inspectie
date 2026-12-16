---
begin: [T25]
eind: [T26]
---

# UC28 — Handhavingsdossier afsluiten

| | |
|---|---|
| Context | systeem (voorstel) + kantoor (bevestiging of manueel) |
| Primaire actor | DBS (voorstel); handhavingsmanager (HHM) bevestigt of sluit manueel |
| Andere actoren | toezichthouder |
| Trigger | alle feiten van het dossier zijn afgehandeld in beide sporen, of de HHM beslist het dossier te sluiten |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een handhavingsdossier sluiten zodra alle feiten erin afgehandeld zijn, zodat dossiers niet eindeloos
groeien. Dit is het **einde van de keten**.

## Begintoestand

**T25 feit afgehandeld** voor het laatste feit van het dossier, of een manuele beslissing van de HHM.
Een feit is afgehandeld als twee sporen gesloten zijn (beslisdocument, A3):

- **sanctie**: een definitieve beslissing; verval van de mogelijkheid tot een bestuurlijke sanctie na
  5 jaar (misdrijf) of 3 jaar (inbreuk), vanaf de afsluiting van het pv of verslag van vaststelling,
  met stuiting en schorsing (Kaderdecreet, art. 35); of regularisatie binnen de termijn van een
  waarschuwing;
- **herstel**: geen publieke schade, een attest, een aanvaarde overdracht aan een andere herstelinstantie
  (UC29), of verjaring (art. 50).

Een sepot sluit niets.

## Hoofdscenario (voorstel van het systeem)

1. Het systeem stelt vast dat **elk vastgesteld feit** in het dossier afgehandeld is, in beide sporen.
2. Het systeem controleert dat er geen actiepunt, termijn of kennisgeving meer open staat.
3. Het systeem **stelt voor het dossier te sluiten**, in de werkvoorraad van de HHM (UC94).
4. De HHM **bevestigt**; het systeem sluit het dossier en meldt dat aan de toezichthouder.

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossier** (UC31): DBS stelt het niet voor om af te sluiten; wie het in het VHP opvolgt,
  sluit het daar af. Wie in DBS een stap zette op het dossier, krijgt het voorstel wel (afspraak
  11/12/2026).
- **Manueel afsluiten**: niet over elk feit is een beslissing terug te vinden (beslissingen van het
  parket staan nu nog niet in het VHP, en komen niet altijd per mail of post binnen om ze in UC30 te
  registreren; beslisdocument, A13). De HHM sluit het dossier manueel af, met een **verplichte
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

Status van het handhavingsdossier, datum en wijze van afsluiten (op voorstel of manueel), reden, wie.

## Regelgeving

Kaderdecreet, art. 35 (verval van de sanctie), art. 50 (verjaring van het herstel) en art. 2, 8°
(het bestuurlijk sepot is voorlopig en herroepbaar). Het afsluiten zelf regelt de wet niet; de afspraak
volgt de beslissing van 8/12/2026 (beslisdocument, A3).

## VHP

Het afsluiten is een eigen status. De API (R115) heeft geen veld om een handhavingsdossier te sluiten
(`PostHandhavingsdossierDto` en `PutHandhavingsdossierDto` hebben alleen interne nummers en een
dossierverantwoordelijke).

## Bron

`vhp-afstemming.md` §1 en `analyse/beslisdocument.md`, deel E; afspraken van 9/12/2026 (voorstel en manueel); beslisdocument, A3.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A3.
