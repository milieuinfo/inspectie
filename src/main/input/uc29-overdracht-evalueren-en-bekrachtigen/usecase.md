---
begin: [T27]
eind: [T14, T28]
---

# UC29 — Overdracht evalueren en beslissing bekrachtigen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), inspectiedienst die overdraagt, VHP |
| Trigger | een inspectiedienst draagt een maatregelendossier met een beveiligingsbeslissing aan ons over (notificatie *overdracht toegevoegd*, UC27) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een maatregelendossier dat een andere inspectiedienst ons overdraagt, aanvaarden of weigeren, en de
beveiligingsbeslissing erin bekrachtigen voor ze vervalt. Een beveiligingsbeslissing van een
toezichthouder vervalt als een bevoegde herstelinstantie ze niet binnen veertien dagen bekrachtigt
(Kaderdecreet, art. 67, §2). Demo 1 van de VHP-training toont dit geval: een gemeentelijke verbalisant
(VCRO) draagt over aan een stedenbouwkundig inspecteur van het departement.

## Begintoestand

**T27 overdracht ontvangen**: een maatregelendossier met een beveiligingsbeslissing, overgedragen aan
onze herstelinstantie (UC27).

## Hoofdscenario

1. Het systeem toont de overdracht in de werkvoorraad (UC94), met het maatregelendossier, de publieke
   schade, de beveiligingsbeslissing, de datum ervan en de einddatum van de bekrachtiging (veertien
   dagen na de datum van de beslissing).
2. De toezichthouder **evalueert** de overdracht: zijn we bevoegd, en willen we de beslissing
   bekrachtigen?
3. Hij **aanvaardt** de overdracht. Vanaf dan is onze herstelinstantie eigenaar van het
   maatregelendossier; de inspectiedienst houdt alleen leesrechten.
4. Hij maakt de **bekrachtigingsbeslissing** op. Door de bekrachtiging geldt de beveiligingsbeslissing
   als een beslissing van onze herstelinstantie (art. 67, §2, tweede lid). Het bestuursdocument volgt
   de documentketen (UC20–UC22).
5. Na de registratie in het VHP (vervolgstap *bekrachtigingsbeslissing* bij de beveiligingsbeslissing,
   UC26) gaat binnen twee werkdagen een afschrift met een beveiligde zending naar alle adressanten
   (art. 67, §2, derde lid; UC23).

## Alternatieve en uitzonderingsscenario's

- **3a. Weigeren**: we zijn niet bevoegd of bekrachtigen niet. De toezichthouder weigert de overdracht;
  de inspectiedienst ziet de weigering en kan een andere herstelinstantie aanspreken. Aanvaard alleen
  als we ook bekrachtigen: een aanvaarde overdracht zonder bekrachtiging loopt vast, want de
  inspectiedienst kan het dossier dan niet meer wijzigen (VHP-training, dia 71).
- **3b. Overdracht geannuleerd** door de inspectiedienst (notificatie *overdracht geannuleerd*, UC27):
  het systeem haalt ze uit de werkvoorraad.
- **4a. Termijn verstreken**: de beveiligingsbeslissing is vervallen. Het systeem meldt het; de
  toezichthouder kan zelf een nieuwe beveiligingsbeslissing nemen in hetzelfde maatregelendossier
  (UC18).
- **Na de bekrachtiging**: het maatregelendossier is van ons; verdere beslissingen volgen UC17 en UC18.
- **Zelf overdragen** (variant, ook voor een maatregelendossier met een handhavingsverzoek, UC32, 7a; alleen als de toezichthouder in het VHP als inspectiedienst werkt of
  een andere herstelinstantie bevoegd is, beslisdocument A14):
  1. Na de registratie van onze beveiligingsbeslissing (UC22) kiest de toezichthouder de bevoegde
     herstelinstantie en draagt het maatregelendossier over.
  2. Het systeem stuurt een kennisgeving aan die herstelinstantie als we niet zeker zijn dat ze
     notificaties ontvangt (UC23).
  3. Het systeem volgt de reactie op (UC27): *aanvaard* (het spoor herstel is voor ons gesloten,
     beslisdocument A3; de bekrachtiging verschijnt als vervolgstap), *geweigerd* of geen reactie
     (aansporen, de overdracht annuleren of een andere herstelinstantie aanspreken). UC24 bewaakt de
     veertien dagen.
  4. Tot de aanvaarding kan de toezichthouder de overdracht verwijderen.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *bekrachtigingsbeslissing*) | UC20 nalezen door de HHM |
| **T28 overdracht aanvaard** (het maatregelendossier is van ons) | UC17, UC18 |
| overdracht geweigerd | einde voor ons |
| variant: overdracht aangeboden, met een taak om de reactie op te volgen | UC27, UC24 |

## Gegevens

Overdracht (maatregelendossier, herstelinstantie, status: aangeboden, aanvaard, geweigerd,
geannuleerd), beveiligingsbeslissing (datum, einddatum bekrachtiging), bekrachtigingsbeslissing
(datum, stuk), kennisgeving aan de adressanten.

## Regelgeving

Kaderdecreet, art. 67, §2 (bekrachtiging binnen veertien dagen, afschrift binnen twee werkdagen;
uitzondering voor categorieën van toezichthouders die de Vlaamse Regering aanwijst), art. 102/2 (beroep
binnen 45 dagen vanaf de kennisgeving van de bekrachtigingsbeslissing).

## VHP

| Call | Gebruik |
|---|---|
| `GET /aansluiter/v1/maatregelendossiers/{maatregelendossierId}/overdrachten` | overdrachten van een maatregelendossier opvragen |
| `PATCH …/overdrachten/{overdrachtId}` (`PatchOverdrachtDto`: `geaccepteerd`) | aanvaarden of weigeren |
| `POST …/overdrachten` (`PostOverdrachtDto`: `herstelinstantie`) | variant: zelf overdragen |
| `DELETE …/overdrachten/{overdrachtId}` | variant: overdracht verwijderen |
| `PostVervolgstapDto` (`soortVervolgstap` = `BEKRACHTIGINGSBESLISSING`) | bekrachtiging registreren, met het stuk van het type *bekrachtigingsbeslissing* |

Notificaties: *overdracht toegevoegd*, *geannuleerd*, *geaccepteerd*, *geweigerd* (UC27).

## Bron

VHP-training *invoeren van maatregelen* (dia's 60–74, demo 1); schema *Maatregelendossier* van de
business (niet gevalideerd: *Evalueer overdracht*, *Accepteer* en *Weiger overdracht*, *Overdracht
verwijderen*); beslisdocument, A12 en A14.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A14.
