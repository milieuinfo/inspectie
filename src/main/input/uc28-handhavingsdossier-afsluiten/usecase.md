---
begin: [T25, T26]
eind: [T26, T25]
---

# UC28 — Handhavingsdossier afsluiten

| | |
|---|---|
| Context | systeem (voorstel) + kantoor (bevestiging, manueel of heropenen) |
| Primaire actor | DBS (voorstel); de behandelaar van het dossier bevestigt of sluit manueel |
| Andere actoren | handhavingsmanager (HHM): krijgt een melding en kan heropenen; toezichthouder |
| Trigger | alle feiten van het dossier zijn afgehandeld in beide sporen, de behandelaar beslist het dossier te sluiten, of de HHM beslist een gesloten dossier te heropenen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een handhavingsdossier sluiten zodra alle feiten erin afgehandeld zijn, zodat dossiers niet eindeloos
groeien. Dit is het **einde van de keten**.

## Begintoestand

**T25 feit afgehandeld** voor het laatste feit van het dossier, of een manuele beslissing van de
behandelaar; voor heropenen **T26 handhavingsdossier gesloten**.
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
3. Het systeem **stelt voor het dossier te sluiten**, in de werkvoorraad van de **behandelaar van het
   dossier** (UC94).
4. De behandelaar **bevestigt**; het systeem sluit het dossier en meldt dat aan de HHM en de
   toezichthouder (beslisdocument, A3).

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossier** (UC31): DBS stelt het niet voor om af te sluiten; wie het in het VHP opvolgt,
  sluit het daar af. Wie in DBS een stap zette op het dossier, krijgt het voorstel wel (afspraak
  11/12/2026).
- **Manueel afsluiten**: niet over elk feit is een beslissing terug te vinden (bv. een beslissing van
  het parket die niet in het VHP staat en niet per mail of post binnenkwam om ze in UC30 te
  registreren; beslisdocument, A13). De behandelaar sluit het dossier manueel af, met een **verplichte
  reden**; de HHM krijgt een melding. De werkvoorraad (UC94) toont dossiers die daarvoor in aanmerking
  komen.
- **Nog open actiepunten**: bij manueel afsluiten toont het systeem ze; de behandelaar bevestigt dat ze
  vervallen.
- **Beslissing op een gesloten dossier** (via het VHP, UC27, of manueel, UC30): het dossier blijft
  gesloten. De beslissing komt bij het feit en de behandelaar krijgt een taak om ze te beoordelen.
- **Heropenen** (begin T26): de **HHM** heropent een gesloten dossier, met een **verplichte reden**, bv.
  als een sepot herroepen wordt of als er na het sluiten nog een stap nodig is. Het dossier krijgt
  weer de toestand van vóór het sluiten (**T25**); de behandelaar zet de volgende stap (bv. UC19) of
  sluit het later opnieuw. Nieuwe feiten openen een nieuw dossier; het stamdossier houdt de historiek
  bij (beslisdocument, A3).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T26 handhavingsdossier gesloten** | — (einde) |
| **T25 feit afgehandeld** (heropend door de HHM) | de stap die nog nodig is, of opnieuw UC28 |

## Gegevens

Status van het handhavingsdossier, datum en wijze van afsluiten (op voorstel of manueel), reden, wie;
datum, reden en wie van een heropening.

## Regelgeving

Kaderdecreet, art. 35 (verval van de sanctie), art. 50 (verjaring van het herstel) en art. 2, 8°
(het bestuurlijk sepot is voorlopig en herroepbaar). Het afsluiten zelf regelt de wet niet; de afspraak
volgt de beslissing van 8/12/2026 (beslisdocument, A3).

## VHP

Het afsluiten en heropenen zijn een eigen status. De API (R115) heeft geen veld om een handhavingsdossier te sluiten
(`PostHandhavingsdossierDto` en `PutHandhavingsdossierDto` hebben alleen interne nummers en een
dossierverantwoordelijke).

## Bron

`vhp-afstemming.md` §1 en `analyse/beslisdocument.md`, deel E; afspraken van 9/12/2026 (voorstel en manueel) en 16/12/2026 (behandelaar, heropenen); beslisdocument, A3.

## Open vragen

Geen.
