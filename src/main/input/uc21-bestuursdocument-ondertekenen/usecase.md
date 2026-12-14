---
begin: [T14, T15]
eind: [T16]
---

# UC21 — Bestuursdocument ondertekenen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1, of TH2 als vervanger) |
| Andere actoren | handhavingsmanager (HHM), afhankelijk van de soort |
| Trigger | een bestuursdocument is klaar om ondertekend te worden |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bestuursdocument gekwalificeerd elektronisch ondertekenen door de juiste ondertekenaars, zodat de
inhoud vastligt en het opgeladen en ter kennis gegeven kan worden.

## Begintoestand

- **T15 bestuursdocument goedgekeurd** (soorten met nalezen), of
- **T14 bestuursdocument opgemaakt** (controleverslag, schriftelijke raadgeving).

## Hoofdscenario

1. Het systeem genereert de definitieve versie (pdf) en plaatst ze in de **handtekenmap**.
2. Het systeem bepaalt de **ondertekenaars uit de soort**:

   | Soort | Ondertekenaars, in volgorde |
   |---|---|
   | controleverslag, schriftelijke raadgeving | TH1 (of TH2) |
   | waarschuwing, pv, verslag van vaststelling, beslissing over publieke schade, bestuurlijke herstelbeslissing, bekrachtigingsbeslissing | TH1 (of TH2), daarna de HHM |
   | uitvoerbaar gewaarmerkte beslissing | wie de beslissing nam of bekrachtigde (Kaderdecreet, art. 70, §1; UC26) |

3. **TH1 ondertekent** met een gekwalificeerde elektronische handtekening, via de **Handtekenmap** van
   Digitaal Vlaanderen (releaseplan, V12): DBS zet het document klaar, de ondertekenaar tekent in de
   Handtekenmap, en DBS haalt het ondertekende document terug.
4. Vraagt de soort het, dan **ondertekent de HHM** daarna.
5. Het systeem registreert het document als ondertekend: de inhoud kan niet meer wijzigen.

## Alternatieve en uitzonderingsscenario's

- **3a. TH1 is er niet**: TH2 ondertekent in zijn plaats.
- **4a. De HHM weigert te ondertekenen**: het document gaat terug naar T14 (bewerken en opnieuw nalezen).
- **5a. Het document hoeft niet naar het VHP** (bv. een controleverslag dat niet opgeladen wordt): de
  keten stopt hier; het document blijft in het stamdossier.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T16 bestuursdocument ondertekend** | UC22 opladen in het VHP, of einde (controleverslag niet opladen) |

## Gegevens

Ondertekenaars (persoon, rol, tijdstip), ondertekende versie (stuk), status.

## Regelgeving

Kaderdecreet, art. 4, §1: raadgevingen, waarschuwingen, pv's, verslagen van vaststelling,
controleverslagen en de bestuursdocumenten van het maatregelenregister worden uitsluitend elektronisch
opgemaakt en voorzien van een **gekwalificeerde elektronische handtekening** (eIDAS, art. 3, 12).

## VHP

Niet rechtstreeks. Het VHP-veld `metadata.soort` van het stuk (`StukSoortEnum`) zegt of het een intern
stuk is **met** of **zonder eID ondertekend**: hier ontstaat die waarde.

## Bron

Userflow *pv opmaken*: "genereer PV → Plaats PV in handtekenmap → handteken PV", "handtekenaars
toezichthouder 1 / (TH2 back-up) HHM". Ondertekening per soort: afspraak 9/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A8.
