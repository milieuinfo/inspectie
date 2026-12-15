---
begin: [T16, T18]
eind: [T14, T17, T18]
---

# UC22 — Bestuursdocument opladen in het VHP

| | |
|---|---|
| Context | systeem |
| Primaire actor | DBS (de applicatie) |
| Andere actoren | VHP; toezichthouder (bij een fout) |
| Trigger | een ondertekend bestuursdocument dat naar het VHP moet |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bestuursdocument en alles wat het VHP erbij nodig heeft, registreren in het VHP, en de
VHP-identificatoren bewaren.

## Begintoestand

**T16 bestuursdocument ondertekend**, of **T18 opladen mislukt** (opnieuw, na verbetering).

## Hoofdscenario

Het systeem voert de calls uit in deze volgorde, en bewaart na elke geslaagde call de VHP-id
(`adms:Identifier` met het VHP als `schemaAgency`):

1. **handhavingsdossier** aanmaken, als het document een dossier opent (waarschuwing; aanvankelijk pv
   of verslag van vaststelling, behalve na een waarschuwing); anders het bestaande dossier gebruiken.
   Vooraf zoekt het systeem (`handhavingsdossiers/zoeken`) of er al een dossier over dezelfde feiten
   bestaat; dat wordt gebruikt, niet opnieuw aangemaakt. De zoekactie vindt alleen dossiers waartoe
   we toegang hebben: onze eigen dossiers en dossiers waaraan een andere entiteit (bv. de politie) ons
   toevoegde (beslisdocument, A2 en C5);
2. **belanghebbenden** aanmaken of opzoeken (INSZ, ondernemingsnummer, OVO-code; het parket uit de
   kieslijst van het VHP);
3. **vastgestelde feiten** aanmaken (`PostVastgesteldFeitDto`), met de **rollen**. Een rol geeft die
   instantie toegang tot het dossier in het VHP; het stuk zelf krijgt ze met een kennisgeving (UC23).

   | Stuk | Rollen op het feit |
   |---|---|
   | pv | vermoedelijke overtreder(s), inspectiedienst, **parket**, **beboetingsinstantie**; de **herstelinstantie** als die niet wijzelf zijn (beslisdocument A14) en er mogelijk maatregelen nodig zijn |
   | verslag van vaststelling | vermoedelijke overtreder(s), inspectiedienst, **beboetingsinstantie**; de **herstelinstantie** zoals bij een pv |
   | waarschuwing, beslissing | vermoedelijke overtreder(s) of adressanten, inspectiedienst; bij een beveiligingsbeslissing van een toezichthouder ook de **herstelinstantie die moet bekrachtigen** |

   *Mogelijk maatregelen nodig* betekent: het stuk bevat een actiepunt of een voorstel tot maatregel; de
   toezichthouder kan dat bijsturen. Andere belanghebbenden krijgen de rol *andere*, met hun
   hoedanigheid;
4. per feit de **locaties** en **rechtsbrononderdelen**;
5. het **stuk** (`PostStukDtoV4`) met de ondertekende inhoud en zijn metadata;
6. de koppeling **stuk–feit**;
7. bij een maatregel: **maatregelendossier**, **publieke schade** en de **beslissing** (UC17, UC18), of
   **hersteldossier** en **herstelbeslissing** (UC19);
8. het systeem toont de toezichthouder de **feedback van de registratie** (geslaagd, met de VHP-nummers);
9. bij een schriftelijke **bestuurlijke beveiligingsbeslissing** (ook de schriftelijke neerslag van een
   mondelinge), een **herstelschikking** of een **bestuurlijke herstelbeslissing**: het systeem haalt
   meteen het **uitvoerbaar te waarmerken document** op uit het VHP (de beslissing met een extra blad
   over de waarmerking) en zet het klaar als bestuursdocument *uitvoerbaar gewaarmerkte beslissing*,
   zonder nalezen, om te ondertekenen (UC21). De kennisgeving van de beslissing wacht op het
   gewaarmerkte stuk: alleen dat stuk gaat naar de adressanten, en die kennisgeving geldt als
   betekening (Kaderdecreet, art. 70, §2; UC23). Een aanmaning wordt niet gewaarmerkt.

## Alternatieve en uitzonderingsscenario's

- **Los stuk** (controleverslag, eventueel raadgeving): stap 2 voor de exploitant (als ontvanger van de
  kennisgeving, zonder rol op een feit) en stap 5.
- **Navolgend stuk**: stappen 5–6 in het bestaande dossier, met de bestaande feiten.
- **Uitvoerbaar gewaarmerkte beslissing** (na stap 9 en UC21): stap 5 met het ondertekende stuk, soort
  *uitvoerbaar gewaarmerkte beslissing*, daarna de **waarmerking** met de datum (`PUT
  …/uitvoerbaar-waarmerken` met `stukId` en `datumUitvoerbaarGewaarmerkt`). Daarna volgt de kennisgeving
  (UC23).
- **Een call mislukt** (validatiefout, onbekende belanghebbende, technische fout): het systeem stopt, bewaart
  wat al geregistreerd is, en maakt een **taak** voor de toezichthouder met de foutmelding. Na
  verbetering herneemt het systeem vanaf de mislukte call, zonder iets dubbel aan te maken.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T17 geregistreerd in het VHP** | UC23 kennisgeving (bij een beslissing die gewaarmerkt wordt: pas met het gewaarmerkte stuk); bij een herstelprocedure UC19; bij een beslissing later UC26 |
| **T14 bestuursdocument opgemaakt** (uitvoerbaar te waarmerken document, stap 9) | UC21 ondertekenen, daarna opnieuw UC22 |
| **T18 opladen mislukt** (met taak) | UC22 opnieuw, na verbetering |

## Gegevens

VHP-identificatoren van dossier, belanghebbenden, feiten, locaties, rechtsbrononderdelen, stuk,
maatregelendossier, publieke schade, beslissing; datum van de waarmerking; status en logboek van het
opladen.

## Regelgeving

- Kaderdecreet, art. 4, §1, derde lid: bewaring in het digitaal klassement (het VHP).
- Art. 9, §2 en §5: het pv gaat naar het openbaar ministerie, een afschrift van het pv of het verslag van
  vaststelling naar de beboetingsinstantie, en, als er mogelijk maatregelen nodig zijn, naar de overheid
  die erover oordeelt (de rollen in stap 3).
- Art. 70, §1 en §2: een schriftelijke herstel- of beveiligingsbeslissing is een uitvoerbare titel als ze
  uitvoerbaar gewaarmerkt is, en kan pas uitgevoerd worden na de betekening ervan, bij
  gerechtsdeurwaardersexploot of met een beveiligde zending.

## VHP

Alle payloads uit de [veldenlijst](../../../../analyse/bronnen/vhp/velden.md), afdelingen
*Vaststellingen* en *Maatregelen en herstel*. Elk verplicht veld moet uit de vorige use cases komen;
de toewijzing per veld staat in UC09, UC16, UC17, UC18 en UC19. Rollen: `POST
/aansluiter/v1/vastgestelde-feiten/{id}/parketten`, `…/beboetingsinstanties`, `…/herstelinstanties`,
`…/inspectiediensten`, `…/vermoedelijke-overtreders`, `/aansluiter/v2/…/andere-belanghebbenden`.
Waarmerken: `GET` en `PUT …/uitvoerbaar-waarmerken` bij een beslissing over publieke schade (alleen een
bestuurlijke beveiligingsbeslissing of een herstelschikking) of een beslissing in een hersteldossier; het
stuk moet intern eID-ondertekend zijn en de datum mag niet vóór de beslissing liggen (Confluence van het
VHP, *Proces – Uitvoerbaar waarmerken van een beslissing*, 14/12/2026).

## Bron

Userflow *pv opmaken*: "selecteer ontvangers → Plaats PV in VHP → feedforward poging om op te laden →
geef feedback registratie VHP". De keuze van de ontvangers is verplaatst naar UC23. Rollen, los stuk en
waarmerken: toets van 14/12/2026; FAQ *kennisgeving* van het VHP (parket, herstelinstantie).

## Open vragen

Geen.
