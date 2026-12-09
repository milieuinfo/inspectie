# UC19 — Herstelbeslissing nemen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), adressant (wordt gehoord) |
| Trigger | een herstelprocedure is gestart en de termijn voor het verweer is voorbij |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

In het hersteldossier een bestuurlijke herstelbeslissing nemen: een herstelbevel, bestuursdwang of geen
maatregelen.

## Begintoestand

**T17 geregistreerd in het VHP** van een beslissing *herstelprocedure* (UC18), met een geslaagde
kennisgeving aan de adressant.

## Hoofdscenario

1. Het systeem maakt het **hersteldossier** per adressant, met de stukken van de herstelprocedure.
2. De toezichthouder voegt het verweer en eventueel het verslag van de hoorzitting toe als stuk.
3. Hij kiest het **type** beslissing: bestuurlijk herstelbevel, bestuursdwang, geen maatregelen.
4. Hij formuleert de maatregelen als actiepunten met termijn, en vult dwangsom, kosten, waarborg en
   bedrag in.
5. Het systeem genereert de bestuurlijke herstelbeslissing.

## Alternatieve en uitzonderingsscenario's

- **Termijn overschreden**: de herstelinstantie beslist binnen honderdtachtig dagen na de kennisgeving
  (art. 54); UC24 bewaakt die termijn.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *bestuurlijke herstelbeslissing*) | UC20 nalezen door de HHM |

## Gegevens

Hersteldossier (adressant, stukken), herstelbeslissing (type, datum, beslissingsinstantie, dwangsom,
kosten, waarborg, maatregelen), actiepunten.

## Regelgeving

Kaderdecreet, art. 52 (bestuurlijke herstelbeslissing: bestuursdwang of herstelbevel), art. 53
(kennisgeving van het voornemen, beveiligde zending), art. 54 (beslissing binnen 180 dagen), art. 98
(administratief beroep).

## VHP

| Payload | Verplichte velden |
|---|---|
| `PostHersteldossierDtoV2` | `herstelprocedureId`, `adressantId`, `stukIds` |
| `PostHersteldossierBeslissingDto` | `type`, `beslissingsinstantie`, `datumBeslissing`, `dwangsom.aanwezig`, `stukId` |
| `PostHersteldossierStukDto` | `stukId` (extra stukken) |

## Bron

`vhp-afstemming.md` §2 (hersteldossier, beslissing in het hersteldossier).

## Open vragen

Geen.
