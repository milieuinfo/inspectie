---
begin: []
eind: [T17, T19, T24, T25]
start: true
---

# UC31 — Handhavingsdossiers uit het VHP inlezen

| | |
|---|---|
| Context | systeem |
| Primaire actor | DBS (de applicatie) |
| Andere actoren | VHP (dossier-module) |
| Trigger | de periodieke inlezing, minstens dagelijks (frequentie: beslisdocument, C9) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Voorstel van de analyse (11/12/2026)**, af te stemmen met de business (beslisdocument, A16).

## Doel

Alle handhavingsdossiers van onze entiteit in het VHP, met hun laatste stand, in DBS hebben en houden:
ook die buiten DBS geregistreerd werden (manueel, tijdens de overgang) en wat anderen later in het VHP
wijzigen (parket, beboetingsinstantie, andere entiteiten). Zo kan iedereen ze raadplegen (UC96) en
kan een nieuwe stap in DBS (bv. een herstelschikking) verder bouwen op feiten die al in het VHP staan.

De inlezing draait vanaf release 0 en blijft lopen, ook als iedereen in DBS werkt (releaseplan). Ze
maakt **geen taken**: opvolgtaken komen alleen voor wat in DBS gestart werd (afspraak 11/12/2026).

## Begintoestand

Geen: een handhavingsdossier van ons in het VHP dat DBS nog niet kent, of waarvan de stand in het VHP
gewijzigd is.

## Hoofdscenario

1. Het systeem zoekt de handhavingsdossiers waartoe onze entiteit toegang heeft: die ze zelf aanmaakte,
   en die waaraan ze werd toegevoegd (beslisdocument, C5).
2. Per dossier dat DBS nog niet kent, haalt het de vastgestelde feiten, belanghebbenden, locaties,
   rechtsbrononderdelen, stukken en beslissingen op, en bewaart het de VHP-id's.
3. Het leidt de **provincie** af uit de gemeente-NIS-code van de locaties van de feiten (het VHP geeft
   bij elke locatie een `gemeenteNiscode`). Een dossier met feiten in twee provincies hoort bij beide;
   een dossier zonder locatie krijgt *provincie onbekend* (een feit in het VHP mag zonder locatie).
4. Het koppelt het dossier aan een **stamdossier** als precies één stamdossier past op
   ondernemingsnummer of capakey, of op een belanghebbende, in deze volgorde: op **INSZ** (zodra de
   grondslag bevestigd is), anders op het **`belanghebbendeId` van het VHP** als DBS die al kent
   (doorgegeven of eerder ingelezen; ook voor buitenlandse belanghebbenden zonder INSZ). Nooit op naam.
   Anders blijft het ongekoppeld en koppelt een gebruiker het één keer (UC96); daarna kent DBS de
   VHP-id. Er komt geen taak (beslisdocument, A10).
5. Het bepaalt per feit de toestand uit wat het VHP bevat: geregistreerd (T17), ter kennis gegeven met
   een lopende termijn (T19), met een vervolgstap (T24), of afgehandeld (T25).

## Alternatieve en uitzonderingsscenario's

- **Dossier al gekend**: het systeem werkt de stand bij. Bij een verschil met DBS is het VHP leidend
  voor de gegevens op de grens (feiten, stukken, beslissingen), en DBS toont het verschil bij het
  dossier.
- **Dossier dat in DBS gestart werd**: de inlezing vult de opvolging via notificaties (UC27) aan en
  vangt een gemiste notificatie op; de taken van dat dossier blijven bestaan.
- **Iemand zet in DBS een stap op een ingelezen dossier** (bv. een herstelbeslissing, UC19): DBS maakt
  alleen taken voor die stap, en wie ze startte, wordt er de behandelaar van. De rest van het dossier
  blijft zonder taken.
- **Wie wat behandelt** is een werkafspraak (de pilot, daarna de uitrol), geen beperking in de
  applicatie. Wat iemand in DBS kan doen, doet hij niet meer manueel in het VHP.

## Eindtoestanden

T17, T19, T24 of T25, per feit; zonder taken.

## Gegevens

Wat het VHP over het dossier bijhoudt, met de VHP-id's (ook het `belanghebbendeId` van elke
belanghebbende); het INSZ van een natuurlijke persoon, alleen om te koppelen en niet op het scherm; de
afgeleide provincie; de koppeling aan het stamdossier; het tijdstip van de laatste inlezing.

## Regelgeving

Geen eigen regels: de inhoud volgt uit wat het VHP bijhoudt.

## VHP

`POST /aansluiter/v1/handhavingsdossiers/zoeken`, `GET /aansluiter/v1/handhavingsdossiers/{id}`,
`GET /aansluiter/v2/samenvatting/handhavingsdossiers`, `GET /aansluiter/v1/vastgestelde-feiten/{id}/locaties`
en de stukken per dossier ([`analyse/bronnen/vhp/`](../../../../analyse/bronnen/vhp/README.md)).
Validaties van *post VastgesteldFeit* en *post VastgesteldFeitLocaties* op Confluence (11/12/2026): een
feit vraagt geen locatie, en een lege POST van locaties verwijdert ze alle.

## Duur

Blijvend: ook na de uitrol wijzigen anderen onze dossiers in het VHP.

## Bron

Afspraken over de overgang en de inlezing (11/12/2026). Storymap (Gliffy), *Bestaande dossiers uit het
VHP synchroniseren* ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument A16 (releaseplan), A17 (logging, voorstel aan de functionaris voor
gegevensbescherming), C9 (frequentie en volume van de inlezing), A10 (grondslag voor het INSZ, voorstel
aan de functionaris voor gegevensbescherming).
