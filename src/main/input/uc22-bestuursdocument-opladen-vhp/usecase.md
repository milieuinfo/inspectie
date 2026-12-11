---
begin: [T16, T18]
eind: [T17, T18]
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
2. **belanghebbenden** aanmaken of opzoeken (INSZ, ondernemingsnummer, OVO-code);
3. **vastgestelde feiten** aanmaken (`PostVastgesteldFeitDto`), met de **rollen**: vermoedelijke
   overtreder(s), inspectiedienst, **parket alleen bij een pv**, **beboetingsinstantie bij pv en verslag
   van vaststelling**, andere belanghebbenden met hoedanigheid;
4. per feit de **locaties** en **rechtsbrononderdelen**;
5. het **stuk** (`PostStukDtoV4`) met de ondertekende inhoud en zijn metadata;
6. de koppeling **stuk–feit**;
7. bij een maatregel: **maatregelendossier**, **publieke schade** en de **beslissing** (UC17, UC18), of
   **hersteldossier** en **herstelbeslissing** (UC19);
8. het systeem toont de toezichthouder de **feedback van de registratie** (geslaagd, met de VHP-nummers).

## Alternatieve en uitzonderingsscenario's

- **Los stuk** (controleverslag, eventueel raadgeving): alleen stap 5.
- **Navolgend stuk**: stappen 5–6 in het bestaande dossier, met de bestaande feiten.
- **Een call mislukt** (validatiefout, onbekende belanghebbende, technische fout): het systeem stopt, bewaart
  wat al geregistreerd is, en maakt een **taak** voor de toezichthouder met de foutmelding. Na
  verbetering herneemt het systeem vanaf de mislukte call, zonder iets dubbel aan te maken.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T17 geregistreerd in het VHP** | UC23 kennisgeving; bij een herstelprocedure UC19; bij een beslissing later UC26 |
| **T18 opladen mislukt** (met taak) | UC22 opnieuw, na verbetering |

## Gegevens

VHP-identificatoren van dossier, belanghebbenden, feiten, locaties, rechtsbrononderdelen, stuk,
maatregelendossier, publieke schade, beslissing; status en logboek van het opladen.

## Regelgeving

Kaderdecreet, art. 4, §1, laatste lid: bewaring in het digitaal klassement (het VHP).

## VHP

Alle payloads uit de [veldenlijst](../../../../analyse/bronnen/vhp/velden.md), afdelingen
*Vaststellingen* en *Maatregelen en herstel*. Elk verplicht veld moet uit de vorige use cases komen;
de toewijzing per veld staat in UC09, UC16, UC17, UC18 en UC19.

## Bron

Userflow *pv opmaken*: "selecteer ontvangers → Plaats PV in VHP → feedforward poging om op te laden →
geef feedback registratie VHP". De keuze van de ontvangers is verplaatst naar UC23.

## Open vragen

Geen.
