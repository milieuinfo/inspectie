# UC71 — Kerncijfers raadplegen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | handhavingsmanager (HHM) |
| Andere actoren | toezichthouder, het datalake |
| Trigger | de HHM wil een overzicht van het toezicht over een periode |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Voorstel van de analyse (11/12/2026)**, af te stemmen met de business (beslisdocument, A16). Buiten de
keten: verandert geen toestand.

## Doel

Kerncijfers over het toezicht raadplegen: controles, ingezette instrumenten, maatregelen en herstel,
per periode, team of inspectietype.

## Begintoestand

Geen.

## Hoofdscenario

1. Het systeem levert de gegevens van de applicatie aan het datalake (releaseplan, V20).
2. De HHM opent het overzicht van de kerncijfers en kiest periode en indeling.
3. Het datalake toont de cijfers.

## Alternatieve en uitzonderingsscenario's

- **De kerncijfers groeien mee**: elke release levert de kerncijfers over wat de vorige release
  opleverde, bv. in release 2 over de controles, vaststellingen, documenten en opvolging van release 1
  (releaseplan; afspraak 11/12/2026). Wat nog niet in DBS gebeurt, staat nog niet in de cijfers.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Welke indicatoren: beslisdocument B14.

## Regelgeving

Geen.

## VHP

Geen: tellingen over feiten en sancties die het VHP zelf bijhoudt, worden niet nagebouwd.

## Bron

Storymap (Gliffy), release *Rapportage-basis*: ingest naar het datalake, dashboard kerncijfers toezicht,
rapportage over maatregelen ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument B14 (indicatoren), A16.
