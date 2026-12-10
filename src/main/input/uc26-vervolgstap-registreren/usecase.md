# UC26 — Vervolgstap registreren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) of HHM |
| Andere actoren | VHP |
| Trigger | er gebeurt iets bij een beslissing die we in het VHP registreerden: een actiepunt is afgesloten, een termijn is verlengd, er is beroep aangetekend, … |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een vervolgstap toevoegen aan een beslissing over publieke schade of een herstelbeslissing in het VHP.

## Begintoestand

**T17 geregistreerd in het VHP** van een beslissing (UC18 of UC19), en een gebeurtenis:
- een actiepunt uit die beslissing is afgesloten of niet uitgevoerd (UC09);
- een melding van uitvoering (UC25);
- een termijn is verlengd in een schriftelijke overeenkomst;
- beroep, bekrachtiging, opheffing of hervorming.

## Hoofdscenario

1. De toezichthouder kiest de beslissing en de **soort vervolgstap**.
2. Hij vult de datum in, eventueel een einddatum, en koppelt een stuk (bv. het attest van uitvoering).
3. Het systeem registreert de vervolgstap in het VHP.

| Uitkomst | Vervolgstap | Doorgeven |
|---|---|---|
| uitvoering vastgesteld bij controle | attest van uitvoering of doorhaling | verplicht |
| termijn verlengd in een schriftelijke overeenkomst | overeenkomst verlenging termijn (einddatum schuift mee) | verplicht |
| de herstelplichtige meldt de uitvoering | melding van uitvoering | optioneel |
| uitvoering niet vastgesteld | attest van niet-uitvoering | optioneel |
| beroep, bekrachtiging, opheffing of hervorming | de overeenkomstige soort | ja |

4. Met een attest van uitvoering of doorhaling is het spoor **herstel** van het feit gesloten. Het feit
   is afgehandeld (T25) als ook het spoor sanctie gesloten is (UC27, UC28; beslisdocument, A3).

## Alternatieve en uitzonderingsscenario's

- **Uitvoerbaar waarmerken** van een beslissing (`PutUitvoerbaarTeWaarmerkenDto`) volgt dezelfde weg.
- Actiepunten uit een raadgeving, controleverslag of interne opvolging leveren **geen** vervolgstap op.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T24 vervolgstap geregistreerd** | UC28 (als het feit daarmee afgehandeld is) |
| **T25 feit afgehandeld** (als ook het spoor sanctie gesloten is) | UC28 handhavingsdossier afsluiten |

## Gegevens

Vervolgstap (soort, datum, einddatum, stuk), VHP-id.

## Regelgeving

Kaderdecreet, art. 72 (melding en controle), art. 82, 4°, i (attest van uitvoering in het
maatregelenregister), art. 51 en 64 (opheffen of wijzigen), art. 98 e.v. (beroep).

## VHP

`PostVervolgstapDto`: `soortVervolgstap`, `datum` (verplicht), `einddatum`, `stukId`; op een beslissing
over publieke schade of in een hersteldossier.

## Bron

`vhp-afstemming.md` §2 (vervolgstap) en `analyse/beslisdocument.md`, deel E.

## Open vragen

Geen.
