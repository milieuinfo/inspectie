# UC83 — Keuzelijsten beheren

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

De keuzelijsten van de applicatie die niet uit het VHP of een register komen (bv. soorten aanleiding) bijhouden, zonder tussenkomst van de ontwikkelaars.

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

Keuzelijst, waarden met label en geldigheid. Lijsten van het VHP (`vhp.ttl`) en van registers worden niet hier beheerd.

## Regelgeving

Geen.

## VHP

Geen.

## Bron

Storymap (Gliffy): *Keuzelijsten beheren* ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument B7 (wie beheert), A16.
