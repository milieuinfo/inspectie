---
begin: [T17]
eind: [T14]
---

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

1. Het systeem maakt het **hersteldossier** per adressant, met de stukken van de herstelprocedure. De
   toezichthouder kiest per adressant welke stukken meegaan, of dezelfde voor allemaal.
2. Hij registreert het **schriftelijk verweer** van de adressant: datum en stuk (art. 53, §2).
3. Vraagt de adressant een **hoorzitting** (art. 53, §3), dan registreert hij de datum van de aanvraag
   en het aanvraagstuk, en na de hoorzitting de datum, de plaats en het **verslag van de hoorzitting**
   (één stuk). Verweer en hoorzitting worden geregistreerd in het hersteldossier, niet in het
   maatregelendossier; ze zijn verplicht als ze voorkomen.
4. Hij kiest het **type** beslissing: herstelbevel, bestuursdwang, geen maatregelen, en het
   **instrument** van de business (bv. *herstelbevel met dwangsom*, *herstelbevel met inperkende
   maatregelen*, *bestuursdwang herstel*; beslisdocument, D9).
5. Hij formuleert de maatregelen als actiepunten met termijn, en vult dwangsom, kosten, waarborg en
   bedrag in. Het instrument bepaalt de standaardwaarden.
6. Het systeem genereert de bestuurlijke herstelbeslissing, met de herstelinstantie als
   beslissingsinstantie.

## Alternatieve en uitzonderingsscenario's

- **Termijn overschreden**: de herstelinstantie beslist binnen honderdtachtig dagen na de kennisgeving
  (art. 54); UC24 bewaakt die termijn.
- **Geen verweer, geen hoorzitting**: de termijn voor het verweer is voorbij zonder reactie; de
  toezichthouder gaat meteen naar stap 4.
- **Advies gevraagd**: wordt vóór de beslissing advies gevraagd (bv. aan de Vlaamse Herstelraad), dan
  komt het als stuk in het hersteldossier.
- **Beroepsbeslissing**: na een vervolgstap *beroep aangetekend* (UC26) neemt de beroepsinstantie een
  beslissing in hetzelfde hersteldossier; die registreert de herstelinstantie in UC30, met de
  beroepsinstantie als beslissingsinstantie, *bevestiging* of *aanpassing*, en bij aanpassing het
  nieuwe type.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *bestuurlijke herstelbeslissing*) | UC20 nalezen door de HHM |

## Gegevens

Hersteldossier (adressant, stukken), schriftelijk verweer (datum, stuk), hoorzitting (datum aanvraag,
datum, plaats, aanvraagstuk, verslag), herstelbeslissing (type, instrument, datum,
beslissingsinstantie, dwangsom, kosten, waarborg, maatregelen), actiepunten.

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
| `PostSchriftelijkVerweerDto` | `datum`, `stukId` |
| `PostHoorzittingDtoV2` | geen verplichte velden; `datumAangevraagd`, `datum`, `tijdstip`, `locatie`, `aanvraagStukId`, `verslagStukId` |

## Bron

`vhp-afstemming.md` §2 (hersteldossier, beslissing in het hersteldossier). VHP-training *invoeren van
maatregelen* (dia's 102–109); lijst van instrumenten van de business.

## Open vragen

Geen.
