# UC14 — Schriftelijke raadgeving opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | — |
| Trigger | de toezichthouder wil een dreigende schending voorkomen met een raadgeving |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een schriftelijke raadgeving richten aan de exploitant om een dreigende normschending, inbreuk of
misdrijf te voorkomen.

## Begintoestand

**T12** of **T13**: een afgesloten controle, typisch met een vaststelling *dreigende schending*.

## Hoofdscenario

1. De toezichthouder kiest de controle(s) en de belanghebbende(n) aan wie de raadgeving gericht is.
2. Hij selecteert de vaststellingen waarop de raadgeving steunt.
3. Hij formuleert de raadgeving, optioneel met **actiepunten** (omschrijving, termijn), die intern
   opgevolgd worden.
4. Het systeem genereert de schriftelijke raadgeving.

## Alternatieve en uitzonderingsscenario's

Geen.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *schriftelijke raadgeving*) | UC21 ondertekenen (geen nalezen door de HHM) |

## Gegevens

Raadgeving (inhoud, ontvangers), vaststellingen, actiepunten.

## Regelgeving

- Kaderdecreet, art. 10, §1: raadgevingen om dreigende normschendingen, inbreuken of misdrijven te
  voorkomen.
- Art. 4, §1, 1°: schriftelijke raadgevingen worden elektronisch opgemaakt, gekwalificeerd ondertekend
  en in het digitaal klassement bewaard.

## VHP

Een stuk met `typeBestuursdocument` = `SCHRIFTELIJKE_RAADGEVING`. Een vastgesteld feit van soort
*controle geen schending* (de *dreigende schending*) vraagt een `handhavingsdossierId`; of een raadgeving
een dossier opent of als los stuk gaat, is nog open (zie *Open vragen*). Actiepunten uit een raadgeving
blijven intern: er is geen VHP-beslissing om een vervolgstap aan te hangen (`vhp-afstemming.md` §5,
vraag 7).

## Bron

Kaderdecreet, art. 10; niet in de userflows.

## Open vragen

<!-- TODO: opent een raadgeving met een dreigende schending een handhavingsdossier in het VHP, of gaat ze als los stuk? Art. 4 vraagt de raadgeving in het digitaal klassement. Voorstel: los stuk, geen dossier, zoals het controleverslag. -->
