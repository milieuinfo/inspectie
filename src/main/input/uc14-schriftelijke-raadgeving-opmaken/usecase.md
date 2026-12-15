---
begin: [T12, T13]
eind: [T14]
---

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
2. Hij selecteert de vaststellingen waarop de raadgeving steunt. Het systeem toont de vaststellingen
   met *dreigende schending* waarop die belanghebbende(n) staan (beslisdocument, A19).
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

Een stuk met `typeBestuursdocument` = `SCHRIFTELIJKE_RAADGEVING`. Een dreigende schending is geen
vastgesteld feit en gaat niet naar het VHP; de raadgeving opent geen handhavingsdossier. Of ze als los
stuk naar het VHP gaat, staat in het beslisdocument (A1). Actiepunten uit een raadgeving
blijven intern: er is geen VHP-beslissing om een vervolgstap aan te hangen (`analyse/beslisdocument.md`, deel E).

## Bron

Kaderdecreet, art. 10; niet in de userflows.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A1.
