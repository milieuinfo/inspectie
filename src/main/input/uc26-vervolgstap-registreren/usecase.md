---
begin: [T17]
eind: [T24, T25]
---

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

   Het attest komt bij de **laatste** beslissing over de publieke schade: na een beroep bij de
   beroepsbeslissing. Een *melding van uitvoering*, een *attest* en een *overeenkomst verlenging termijn*
   verschijnen in het maatregelenregister; registreer ze dus als ze er zijn.
4. Met een attest van uitvoering of doorhaling is het spoor **herstel** van het feit gesloten. Het feit
   is afgehandeld (T25) als ook het spoor sanctie gesloten is (UC27, UC28; beslisdocument, A3).

## Alternatieve en uitzonderingsscenario's

- **Beroep**: eerst de vervolgstap *administratief* of *gerechtelijk beroep aangetekend*; de
  beroepsbeslissing volgt daarna (UC30). Bij het DABM eerst het administratief beroep (bij de minister)
  en daarna het gerechtelijk beroep (bv. bij de Raad van State), elk met zijn beroepsbeslissing.
- **Bekrachtigingsbeslissing** bij de beveiligingsbeslissing van een inspectiedienst: zie UC29.
- **Uitvoerbaar waarmerken** (Kaderdecreet, art. 70): wordt een beslissing niet uitgevoerd, dan maakt de
  herstelinstantie er een uitvoerbare titel van.
  1. Het systeem genereert het uitvoerbaar te waarmerken document: de beslissing met een extra blad,
     eventueel met een toelichting.
  2. De herstelinstantie ondertekent het (UC21); de stap mag tussendoor gepauzeerd worden.
  3. Het systeem laadt het ondertekende stuk op als *uitvoerbaar gewaarmerkte beslissing*, met de datum
     (`PutUitvoerbaarTeWaarmerkenDto`).
  4. Het systeem bezorgt het met een kennisgeving aan de gerechtsdeurwaarder (UC23). Termijnen en
     dwangsommen lopen pas na de betekening (art. 70, §2–§4).
- **Inning van een verbeurde dwangsom** (*inning dwangsom* in de lijst van de business; art. 70, §1):
  voor de individueel geïdentificeerde adressanten is de uitvoerbaar gewaarmerkte beslissing zelf de
  titel voor de inning van verbeurde dwangsommen, uitvoeringskosten en andere bedragen. De
  herstelinstantie bezorgt ze aan de gerechtsdeurwaarder, met wat er verschuldigd is. Alleen voor
  bedragen van niet individueel geïdentificeerde adressanten (art. 65, §5) of van derden (art. 71, §2)
  maakt ze een gemotiveerd **dwangbevel** op en waarmerkt het uitvoerbaar; het VHP kent geen stuktype
  *dwangbevel* (beslisdocument, C8). De invordering zelf doet de deurwaarder; de betaling opvolgen is
  beslisdocument, A15.
- Actiepunten uit een raadgeving, controleverslag of interne opvolging leveren **geen** vervolgstap op.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T24 vervolgstap geregistreerd** | UC24 (een verlengde termijn bewaken), UC30 (beroepsbeslissing, na een beroep) |
| **T25 feit afgehandeld** (als ook het spoor sanctie gesloten is) | UC28 handhavingsdossier afsluiten |

## Gegevens

Vervolgstap (soort, datum, einddatum, stuk), VHP-id.

## Regelgeving

Kaderdecreet, art. 70 (uitvoerbaar waarmerken, dwangbevel, betekening), art. 72 (melding en
controle), art. 82, 4°, i (attest van uitvoering in het maatregelenregister), art. 51 en 64 (opheffen
of wijzigen), art. 98 en 102/2 (beroep).

## VHP

`PostVervolgstapDto`: `soortVervolgstap`, `datum` (verplicht), `einddatum`, `stukId`; op een beslissing
over publieke schade of in een hersteldossier.

## Bron

`vhp-afstemming.md` §2 (vervolgstap) en `analyse/beslisdocument.md`, deel E. VHP-training *invoeren
van maatregelen* (dia's 54–58, 119–125).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A15, C8.
