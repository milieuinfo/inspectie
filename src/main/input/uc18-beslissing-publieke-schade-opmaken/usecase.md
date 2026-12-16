---
begin: [T21, T23, T28]
eind: [T14]
---

# UC18 — Beslissing over publieke schade opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1), die zelf weet voor welke beslissingen hij bevoegd is (beslisdocument A14) |
| Andere actoren | HHM (nalezen, ondertekenen), de collega die een beveiligingsbeslissing bekrachtigt (UC29) |
| Trigger | er is publieke schade vastgesteld en de herstelinstantie kiest een maatregel |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een beslissing nemen over de publieke schade, in de vorm van een bestuursdocument met maatregelen,
adressanten en een termijn. De **soort** beslissing is een variant van deze use case.

Maatregelen staan altijd in een **eigen** beslissing en bestuursdocument, nooit alleen in een
waarschuwing, pv of verslag van vaststelling: alleen zo verschijnen ze in het maatregelenregister, waar
notarissen en vastgoedmakelaars ze zien. Bestaat de beslissing al als het pv wordt opgemaakt, dan kan ze
als bijlage bij het pv (VHP-training *invoeren van maatregelen*, dia 79; beslisdocument, deel E).

## Begintoestand

- **T23 publieke schade vastgesteld**, of
- **T28 overdracht aanvaard** (UC29): het maatregelendossier is van ons en we nemen de volgende beslissing, of
- **T21 termijn verstreken** van een aanmaning of herstelschikking (volgende stap: herstelprocedure of
  herstelbeslissing).

## Hoofdscenario

1. De toezichthouder kiest de **soort beslissing** (zie tabel) en, waar de soort dat toelaat, het
   **instrument** van de business (het template: bv. *beveiligingsbevel met dwangsom*; beslisdocument,
   D9). DBS beperkt de soorten niet: onze dienst is herstelinstantie, en de toezichthouder weet zelf
   of hij persoonlijk bevoegd is (beslisdocument, A14).
2. Hij kiest de **publieke schade** waarop de beslissing slaat.
3. Hij kiest de **adressanten**: de belanghebbenden tot wie de beslissing gericht is (alleen
   belanghebbenden van de betrokken feiten). Bij een bestuurlijke beveiligingsbeslissing zijn ze in het
   VHP niet verplicht.
4. Hij formuleert de **maatregelen** (`SoortMaatregelEnum`: feitelijk herstel volledig, gelijkwaardig
   of gedeeltelijk, financieel herstel, inperkend, andere) als **actiepunten** met een
   **uitvoeringstermijn als duur**.
5. Hij vult de velden van de soort in: bestuursdwang, dwangsom (aanwezig, omschrijving), kosten,
   waarborg, regres of retentie, en of er maatregelen aanwezig zijn (bij een herstelschikking, vanaf
   oktober 2026). Bij een bestuurlijke beveiligingsbeslissing ook: **verzegeling** (ja/nee, met
   omschrijving; art. 63, §4) en of het een **mondelinge beslissing** was (art. 67, §1). Bij een
   beslissing op een handhavingsverzoek: **ontvankelijk** (ja/nee). Het instrument bepaalt de standaardwaarden: *herstelbevel met dwangsom en
   bestuursdwang* zet dwangsom en bestuursdwang op ja.
6. Bij een bestuurlijke beveiligingsbeslissing vraagt het systeem **bekrachtiging nodig?**, met *ja* als
   voorstel (Kaderdecreet, art. 67, §2; beslisdocument, A14). De toezichthouder beslist zelf: wie
   herstelinstantie is, kiest *nee*. Bij *ja* duidt hij de **persoon aan die bekrachtigt**; zonder
   persoon rondt hij de stap niet af. Na de registratie in het VHP (UC22) krijgt die persoon een taak
   *bekrachtigen* (UC29).
7. Hij bewerkt de tekst; het systeem genereert het bestuursdocument.

| Soort (VHP) | Wanneer | Kaderdecreet |
|---|---|---|
| aanmaning | de overtreder aanmanen tot regularisatie, feitelijk herstel of inperkende maatregelen, met een termijn | art. 49 |
| herstelschikking | een overeenkomst over herstel met de overtreder | art. 60 e.v. |
| bestuurlijke beveiligingsbeslissing | dreigende of toenemende schade stoppen; ook stakingsbevel bij verhinderd toezicht | art. 63, 65, 67, 102 |
| herstelprocedure (start) | het voornemen om herstel bestuurlijk op te leggen, met beveiligde zending aan de vermoedelijke overtreder | art. 53 |
| publieke herstelvordering | herstel vorderen bij de rechter; met een kennisgeving vanuit het maatregelendossier aan het parket, samen met het advies van de Vlaamse Herstelraad als dat bij de publieke schade staat (UC17) | art. 56 |
| dagvaarding (burgerlijk) | de herstelinstantie dagvaardt zelf; een strafrechtelijke dagvaarding van het parket is een extern stuk (UC30) | art. 56 |
| beslissing op handhavingsverzoek | antwoord op een verzoek van een derde (UC32), met de verzoeker als adressant; alleen een herstelinstantie | art. 96 |

De gerechtelijke herstel- en beveiligingsbeslissing, de beroepsbeslissing en de akte van art. 85, §4
neemt een ander (rechter, beroepsinstantie, notaris): de herstelinstantie registreert ze in UC30.

## Alternatieve en uitzonderingsscenario's

- **Mondelinge beveiligingsbeslissing**: ter plaatse genomen, binnen vijf werkdagen schriftelijk
  bevestigd (art. 67, §1); het schriftelijke document volgt deze use case.
- **Horen vóór een beveiligingsbeslissing** (art. 67, §1): de adressanten worden vooraf gehoord, tenzij
  de spoed dat verhindert; dan vermeldt de beslissing waarom. Werd ter plaatse gehoord, dan registreert
  de toezichthouder een **hoorzitting** bij de beveiligingsbeslissing.
- **6a. Geen bekrachtiging nodig**: de toezichthouder kiest *nee*, zonder verplichte reden. De keuze
  wordt bewaard bij de beslissing; er komt geen taak.
- **6b. Een andere herstelinstantie is bevoegd** (bv. een gemeente): na de registratie in het VHP
  draagt de toezichthouder het maatregelendossier over; die herstelinstantie bekrachtigt binnen
  veertien dagen (UC29, variant *zelf overdragen*). UC24 bewaakt die termijn.
- **Tweede herstelprocedure**: voor dezelfde publieke schade en dezelfde adressant start geen tweede
  herstelprocedure zolang de eerste herstelbeslissing geldt en niet herroepen is. Het systeem
  waarschuwt; het VHP houdt het niet tegen (VHP-training, dia 109).
- **Opheffing of wijziging** van een eerdere maatregel (art. 51, 64): geregistreerd als vervolgstap
  (UC26).
- **Start herstelprocedure** (de *kennisgeving* of *intentiebrief*, art. 53): na registratie in het VHP
  volgt per adressant een hersteldossier en de herstelbeslissing (UC19).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort: de gekozen beslissing) | UC20 nalezen door de HHM |

## Gegevens

Beslissing over publieke schade (soort, instrument, datum, adressanten, maatregelen, termijn,
bestuursdwang, dwangsom, kosten, waarborg, maatregelen aanwezig, verzegeling, mondelinge beslissing,
ontvankelijk; bij een beveiligingsbeslissing: bekrachtiging nodig, wie bekrachtigt), hoorzitting bij een
beveiligingsbeslissing, actiepunten, bestuursdocument.

## Regelgeving

Zie tabel; verder art. 4, §1, 5° (bestuursdocumenten van het maatregelenregister: elektronisch en
gekwalificeerd ondertekend), art. 82 (inhoud van het maatregelenregister).

## VHP

`PostPubliekeSchadeBeslissingDtoV2`, met per soort o.a. verplicht: `publiekeSchadeIds`, `datumBeslissing`,
`stukId` en (behalve bij een bestuurlijke beveiligingsbeslissing) `adressantIds`. Verder per soort
(volledige lijst in de [veldenlijst](../../../../analyse/bronnen/vhp/velden.md)):

| Soort | Bijkomend verplicht |
|---|---|
| herstelschikking | `bestuursdwang`, `dwangsom.aanwezig`, `maatregelenAanwezig`; bij regres of retentie `type` en `percentage`; bij kosten, waarborg of bedrag het bedrag (en de valuta) |
| bestuurlijke beveiligingsbeslissing | `bestuursdwang`, `dwangsom.aanwezig`, `verzegeling.verzegeld`, `mondelingeBeslissing` |
| publieke herstelvordering, dagvaarding | bij een bedrag de waarde en de valuta; bij een dagvaarding `herstelOfBeveiliging` |
| beslissing op handhavingsverzoek | `ontvankelijk` |

Optioneel: `soortMaatregelen`, `einddatum` (de einddatum is pas bekend na de kennisgeving, UC23/UC24).

## Bron

`vhp-afstemming.md` §2 en `analyse/beslisdocument.md`, deel E. Userflow *pv opmaken*: "Maak aanmaning → formuleer actiepunten →
koppel aan vaststelling (optioneel)"; in de flow een onderdeel van het pv, volgens art. 49 een beslissing
van de herstelinstantie. VHP-training *invoeren van maatregelen* (dia's 49–53, 79, 98–117); lijst van
instrumenten van de business; schema *Maatregelendossier* van de business (niet gevalideerd).

## Open vragen

Geen.
