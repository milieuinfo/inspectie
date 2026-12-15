---
begin: [T13]
eind: [T14]
---

# UC15 — Waarschuwing opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen) |
| Trigger | de toezichthouder geeft de overtreder de kans zich in regel te stellen, in plaats van meteen een pv op te maken |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een waarschuwing richten aan de overtreder, met actiepunten en een termijn om zich in regel te stellen,
de schadelijke gevolgen te herstellen en het bewijs te leveren. De waarschuwing **opent een
handhavingsdossier**.

## Begintoestand

**T13 controle afgesloten met schending**.

## Hoofdscenario

1. De toezichthouder kiest de **vermoedelijke overtreder(s)**; het systeem toont alleen de
   vastgestelde feiten waarin zij de rol *vermoedelijke overtreder* hebben, met hun vaststellingen (uit
   een of meer controles; beslisdocument, A19).
2. Hij selecteert de feiten (nieuwe feiten).
3. Per vaststelling formuleert hij **actiepunten**: omschrijving en **uitvoeringstermijn als duur**
   ("binnen 60 dagen"), eventueel in fasen; verschillende termijnen per feit zijn mogelijk.
4. Hij voegt de gegevens uit het stamdossier toe (beschrijving bedrijf: naam, adres, KBO-nummer,
   functiehouders; vergunningen) en de beschrijving van de controle.
5. Hij bewerkt de tekst (optioneel).
6. Het systeem genereert de waarschuwing met een **waarschuwingsnummer**.

## Alternatieve en uitzonderingsscenario's

- **2a. Een feit dat al in een handhavingsdossier zit**: geen waarschuwing over hetzelfde feit; de
  opvolging gaat met een navolgend stuk (UC16).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *waarschuwing*) | UC20 nalezen door de HHM |

Verder in de keten: na de kennisgeving loopt de termijn (UC24). Wordt de termijn of de bewijsvoering
genegeerd, dan volgt een **aanvankelijk pv of verslag van vaststelling in hetzelfde handhavingsdossier**
(UC16). Stelt de overtreder zich binnen de termijn in regel, dan sluit het spoor sanctie van het feit
zonder pv (beslisdocument, A3).

## Gegevens

Waarschuwing (nummer, inhoud), vastgestelde feiten, actiepunten (omschrijving, termijn als duur),
belanghebbenden met rol en hoedanigheden, nieuw handhavingsdossier.

## Regelgeving

- Kaderdecreet, art. 10, §2: de waarschuwing, met een termijn; alleen een pv of verslag van vaststelling
  als de termijn of de bewijsvoering genegeerd wordt; termijnen per feit en in fasen.
- Art. 4, §1, 1°: elektronisch, gekwalificeerd ondertekend, in het digitaal klassement.
- Art. 7: de termijn begint te lopen na de kennisgeving.

## VHP

Bij het opladen (UC22): een nieuw **handhavingsdossier** (`internNummerInspectiedienst` = ons
dossiernummer), de **vastgestelde feiten** met hun rollen, locaties en rechtsbrononderdelen (zie UC09),
en een **stuk** met `typeBestuursdocument` = `WAARSCHUWING`, gekoppeld aan de feiten.

Beslist op 08/12/2026 (beslisdocument, A1): een handhavingsdossier begint met het eerste stuk over
nieuwe feiten, ook een waarschuwing; een pv na een genegeerde waarschuwing komt als aanvankelijk pv in
hetzelfde dossier.

## Bron

Userflow *pv opmaken*: "Maak waarschuwing → formuleer actiepunten", "actiepunt geformuleerd in
waarschuwing, waarschuwingsnummer na datum (controle)". In de flow is de waarschuwing een onderdeel van
het pv; volgens art. 10 is ze een apart bestuursdocument dat het pv vervangt.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A1, B9.
