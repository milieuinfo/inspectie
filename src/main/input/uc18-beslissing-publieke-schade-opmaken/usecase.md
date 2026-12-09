# UC18 — Beslissing over publieke schade opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen) |
| Trigger | er is publieke schade vastgesteld en de herstelinstantie kiest een maatregel |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een beslissing nemen over de publieke schade, in de vorm van een bestuursdocument met maatregelen,
adressanten en een termijn. De **soort** beslissing is een variant van deze use case.

## Begintoestand

- **T23 publieke schade vastgesteld**, of
- **T21 termijn verstreken** van een aanmaning of herstelschikking (volgende stap: herstelprocedure of
  herstelbeslissing).

## Hoofdscenario

1. De toezichthouder kiest de **soort beslissing** (zie tabel).
2. Hij kiest de **publieke schade** waarop de beslissing slaat.
3. Hij kiest de **adressanten**: de belanghebbenden tot wie de beslissing gericht is (alleen
   belanghebbenden van de betrokken feiten).
4. Hij formuleert de **maatregelen** (`SoortMaatregelEnum`: feitelijk herstel volledig, gelijkwaardig
   of gedeeltelijk, financieel herstel, inperkend, andere) als **actiepunten** met een
   **uitvoeringstermijn als duur**.
5. Hij vult de velden van de soort in: bestuursdwang, dwangsom (aanwezig, omschrijving), kosten,
   waarborg, regres of retentie.
6. Hij bewerkt de tekst; het systeem genereert het bestuursdocument.

| Soort (VHP) | Wanneer | Kaderdecreet |
|---|---|---|
| aanmaning | de overtreder aanmanen tot regularisatie, feitelijk herstel of inperkende maatregelen, met een termijn | art. 49 |
| herstelschikking | een overeenkomst over herstel met de overtreder | art. 60 e.v. |
| bestuurlijke beveiligingsbeslissing | dreigende of toenemende schade stoppen; ook stakingsbevel bij verhinderd toezicht | art. 63, 65, 67, 102 |
| herstelprocedure (start) | het voornemen om herstel bestuurlijk op te leggen, met beveiligde zending aan de vermoedelijke overtreder | art. 53 |
| publieke herstelvordering, dagvaarding | herstel vorderen bij de rechter | art. 56 |
| beslissing op handhavingsverzoek | antwoord op een verzoek van een derde (UC01) | art. 96 |

## Alternatieve en uitzonderingsscenario's

- **Mondelinge beveiligingsbeslissing**: ter plaatse genomen, binnen vijf werkdagen schriftelijk
  bevestigd (art. 67, §1); het schriftelijke document volgt deze use case.
- **Opheffing of wijziging** van een eerdere maatregel (art. 51, 64): geregistreerd als vervolgstap
  (UC26).
- **Start herstelprocedure**: na registratie in het VHP volgt het hersteldossier en de herstelbeslissing
  (UC19).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort: de gekozen beslissing) | UC20 nalezen door de HHM |

## Gegevens

Beslissing over publieke schade (soort, datum, adressanten, maatregelen, termijn, bestuursdwang,
dwangsom, kosten, waarborg), actiepunten, bestuursdocument.

## Regelgeving

Zie tabel; verder art. 4, §1, 5° (bestuursdocumenten van het maatregelenregister: elektronisch en
gekwalificeerd ondertekend), art. 82 (inhoud van het maatregelenregister).

## VHP

`PostPubliekeSchadeBeslissingDtoV2`, met per soort o.a. verplicht: `publiekeSchadeIds`, `adressantIds`,
`datumBeslissing`, `stukId`; bij een herstelschikking ook `bestuursdwang` en `dwangsom.aanwezig`.
Optioneel: `soortMaatregelen`, `einddatum` (de einddatum is pas bekend na de kennisgeving, UC23/UC24).

## Bron

`vhp-afstemming.md` §2 en §5, vraag 6. Userflow *pv opmaken*: "Maak aanmaning → formuleer actiepunten →
koppel aan vaststelling (optioneel)"; in de flow een onderdeel van het pv, volgens art. 49 een beslissing
van de herstelinstantie.

## Open vragen

<!-- TODO: welke soorten gebruikt de inspectie zelf, en welke (dagvaarding, publieke herstelvordering) gaan via een andere dienst? -->
