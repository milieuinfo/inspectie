# UC81 — Sjabloon beheren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | wie het functioneel beheer doet (beslisdocument, B7) |
| Andere actoren | — |
| Trigger | een nieuwe of gewijzigde inhoud moet in gebruik komen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Voorstel van de analyse (11/12/2026)**, af te stemmen met de business (beslisdocument, A16). Beheer,
buiten de keten: verandert geen toestand.

## Doel

Sjablonen voor bestuursdocumenten en verslagen opladen, aanpassen, testen en activeren, met versies die vanaf een ingangsdatum gelden, per inspectietype en soort document, zodat UC13–UC19 een document uit het juiste sjabloon opmaken.

## Begintoestand

Geen.

## Hoofdscenario

1. De beheerder maakt een nieuwe versie aan of wijzigt een ontwerp.
2. Hij test de versie zonder dat gebruikers ze zien.
3. Hij activeert de versie, met een ingangsdatum; de vorige versie blijft bewaard voor wat er al mee
   gemaakt werd.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Sjabloon (soort document, inspectietype, versie, ingangsdatum, status), de gegevens die het invult (placeholders) en welke daarvan verplicht zijn.

## Regelgeving

Geen.

## VHP

Geen.

## Bron

Storymap (Gliffy): *Sjablonen opladen en activeren*, *Placeholders en verplichte gegevens*, *Sjabloon aanpassen en testen*, *Versies met ingangsdatum*, *Sjabloon per thema en documenttype* ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument B7 (wie beheert), A16.
