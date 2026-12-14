---
begin: [T14, T15]
eind: [T16]
---

# UC21 — Bestuursdocument ondertekenen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1, of TH2 als vervanger) |
| Andere actoren | handhavingsmanager (HHM, via de ondertekengroep van de dienst), afhankelijk van de soort; Digitaal Ondertekenen |
| Trigger | een bestuursdocument is klaar om ondertekend te worden |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bestuursdocument gekwalificeerd elektronisch ondertekenen door de juiste ondertekenaars, zodat de
inhoud vastligt en het opgeladen en ter kennis gegeven kan worden.

## Begintoestand

- **T15 bestuursdocument goedgekeurd** (soorten met nalezen), of
- **T14 bestuursdocument opgemaakt** (controleverslag, schriftelijke raadgeving, en het uitvoerbaar te
  waarmerken document dat UC22 klaarzet na het opladen van een beslissing).

## Hoofdscenario

1. Het systeem genereert de definitieve versie (pdf). Voor een uitvoerbaar te waarmerken beslissing is
   dat het document dat het VHP aanmaakt: de beslissing met een extra blad over de waarmerking (UC22).
2. Het systeem bepaalt de **ondertekenaars uit de soort**:

   | Soort | Ondertekenaars, in volgorde |
   |---|---|
   | controleverslag, schriftelijke raadgeving | TH1 (of TH2) |
   | waarschuwing, pv, verslag van vaststelling, beslissing over publieke schade, bestuurlijke herstelbeslissing, bekrachtigingsbeslissing | TH1 (of TH2), daarna de **ondertekengroep** van de HHM's van de dienst |
   | uitvoerbaar te waarmerken beslissing (UC22) | wie de beslissing nam of bekrachtigde (Kaderdecreet, art. 70, §1): TH1 voor zijn eigen beslissing, ook voor de schriftelijke neerslag van een mondelinge beveiligingsbeslissing; de ondertekenaars van de bekrachtiging voor een bekrachtigde beslissing |
   | uitvoerbaar gewaarmerkt dwangbevel (UC26; alleen als we zelf herstelinstantie zijn, beslisdocument A14 en C8) | de herstelinstantie (art. 70, §1, tweede lid): TH1, daarna de ondertekengroep |

   De **ondertekengroep** is een groep van de organisatie in Digitaal Ondertekenen met alle HHM's en
   vervangers van de dienst die mogen ondertekenen. Het maakt niet uit wie van hen tekent: na de eerste
   handtekening gaat de werkstroom verder. Zo houdt een afwezige HHM niets tegen. Het functioneel beheer
   houdt de leden bij in Digitaal Ondertekenen; het systeem kent per dienst alleen de naam van de groep.
   Een toezichthouder ondertekent altijd persoonlijk: geen groep en geen *gedelegeerd ondertekenen*.
3. Het systeem biedt het document aan als **werkstroom in Digitaal Ondertekenen** van Digitaal Vlaanderen
   (releaseplan, V12), met de ondertekenaars in volgorde. Als het TH1 te zien geeft, toont het ook de
   wijzigingen die de HHM bij het nalezen aanbracht (UC20, 3b).
4. **TH1 ondertekent** met een gekwalificeerde elektronische handtekening (eID of itsme).
5. Vraagt de soort het, dan **ondertekent een lid van de ondertekengroep** daarna.
6. Het systeem haalt het ondertekende document terug, bewaart wie tekende (ook wie uit de groep), en
   registreert het als ondertekend: de inhoud kan niet meer wijzigen.

## Alternatieve en uitzonderingsscenario's

- **3a. Noodprocedure: zelf ondertekenen.** Altijd beschikbaar, zodat het werk niet stilvalt als
  Digitaal Ondertekenen of de koppeling ermee niet werkt.
  1. De ondertekenaar kiest in zijn werkvoorraad *zelf ondertekenen*, voor één of meer documenten, en
     downloadt de pdf's.
  2. Hij ondertekent ze buiten de applicatie met een gekwalificeerde elektronische handtekening, bv. in
     de webtoepassing van Digitaal Ondertekenen of lokaal met de eID.
  3. Hij laadt de ondertekende pdf's op. Het systeem controleert per document:
     - de handtekening is **geldig en gekwalificeerd**;
     - de **inhoud is ongewijzigd**: het opgeladen document is het klaargezette document, met alleen een
       handtekening erbij (voor de HHM: de versie met de handtekening van TH1).
  4. Klopt alles, dan gaat het verder bij stap 5 of 6, en bewaart het systeem de ondertekenaar uit het
     certificaat en dat de noodprocedure gebruikt werd. Klopt het niet, dan meldt het systeem waarom, en
     blijft het document te ondertekenen.
  5. Staat het document al in een werkstroom van Digitaal Ondertekenen, dan trekt het systeem die in
     zodra dat kan; een handtekening die daar later toch binnenkomt, wordt gelogd en niet gebruikt.
- **4a. TH1 is er niet**: TH2 ondertekent in zijn plaats, als hij de vaststellingen mee deed en bij de
  eigen dienst hoort. Is ook TH2 er niet, dan wacht het document; de werkvoorraad van de HHM toont het,
  met de uiterste datum als er een wettelijke termijn loopt (UC20).
- **5a. De HHM weigert te ondertekenen**: de handtekening van TH1 vervalt en het document gaat terug naar
  T14: bewerken, opnieuw nalezen (UC20) en opnieuw ondertekenen. De geweigerde versie blijft in de
  historiek.
- **6a. Het document hoeft niet naar het VHP** (bv. een controleverslag dat niet opgeladen wordt): de
  keten stopt hier; het document blijft in het stamdossier.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T16 bestuursdocument ondertekend** | UC22 opladen in het VHP, of einde (controleverslag niet opladen) |

## Gegevens

Ondertekenaars (persoon, rol, tijdstip; bij een groep wie tekende), ondertekende versie (stuk),
werkstroom in Digitaal Ondertekenen, gebruik van de noodprocedure, status.

## Regelgeving

- Kaderdecreet, art. 4, §1: raadgevingen, waarschuwingen, pv's, verslagen van vaststelling,
  controleverslagen en de bestuursdocumenten van het maatregelenregister worden uitsluitend elektronisch
  opgemaakt en voorzien van een **gekwalificeerde elektronische handtekening** (eIDAS, art. 3, 12). Ook
  de noodprocedure levert zo'n handtekening op.
- Art. 70, §1: de uitvoerbaar gewaarmerkte beslissing wordt gewaarmerkt door wie de beslissing nam of
  bekrachtigde.

## VHP

Niet rechtstreeks. Het VHP-veld `metadata.soort` van het stuk (`StukSoortEnum`) zegt of het een intern
stuk is **met** of **zonder eID ondertekend**: hier ontstaat die waarde. Een uitvoerbaar gewaarmerkte
beslissing moet intern eID-ondertekend zijn, anders weigert het VHP de waarmerking (UC22).

## Bron

Userflow *pv opmaken*: "genereer PV → Plaats PV in handtekenmap → handteken PV", "handtekenaars
toezichthouder 1 / (TH2 back-up) HHM". Ondertekening per soort: afspraak 9/12/2026. De Digitale
Handtekenmap is sinds oktober 2023 vervangen door Digitaal Ondertekenen (SigningHub). Groepen en
delegatie: documentatie van Digitaal Ondertekenen op de publieke Confluence van Digitaal Vlaanderen
(*Groepen*, *Instellingen: handtekeningen, delegatie en meldingen*, geraadpleegd op 14/12/2026).
Ondertekengroep, noodprocedure en de uitvoerbaar te waarmerken beslissing: toets van 14/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A8.
