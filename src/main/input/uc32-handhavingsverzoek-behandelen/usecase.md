---
begin: [T01, T12, T13]
eind: [T23]
---

# UC32 — Handhavingsverzoek behandelen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1); onze dienst is herstelinstantie, en hij weet zelf of hij persoonlijk bevoegd is (beslisdocument, A14) |
| Andere actoren | HHM (nalezen, ondertekenen), verzoeker, bevoegde herstelinstantie, VHP |
| Trigger | een handhavingsverzoek is geregistreerd als aanleiding (UC01, 1a), of de controle die erop volgde is afgesloten (UC12) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een handhavingsverzoek tot een beslissing brengen. Anders dan bij een klacht, melding of incident
volgt op een handhavingsverzoek altijd een formele beslissing, een inwilliging of een niet-inwilliging,
die de verzoeker uiterlijk 60 dagen na de kennisgeving van het verzoek bereikt
(Omgevingshandhavingsbesluit, art. 13, §3). In het VHP hoort het verzoek als stuk bij de publieke
schade in een maatregelendossier; de *beslissing op handhavingsverzoek* wordt gepubliceerd in het
maatregelenregister, en de verzoeker ziet ze in Mijn Burgerprofiel of het e-loket ondernemers. Alleen
een herstelinstantie mag die beslissing ingeven; een inspectiedienst geeft het verzoek in en draagt
over of informeert de herstelinstantie.

Deze use case houdt het verzoek bij van de registratie tot de beslissing en gebruikt daarvoor de
bestaande stappen: de controle (UC02–UC12), de publieke schade (UC17), de beslissing (UC18), de
overdracht (UC29, variant *zelf overdragen*), de kennisgeving (UC23) en de termijnbewaking (UC24).

## Begintoestand

- **T01 aanleiding geregistreerd**, van de soort *handhavingsverzoek* (UC01, 1a), met de datum van
  kennisgeving van het verzoek, de verzoeker en het verzoek als stuk;
- **T12** of **T13 controle afgesloten**, voor een controle die uit het verzoek voortkwam.

## Hoofdscenario

1. Het systeem toont het verzoek in de werkvoorraad (UC94), met de uiterste beslisdatum.
2. De toezichthouder gaat na of we **bevoegd** zijn: een verzoek over milieuvoorschriften hoort bij een
   bevoegde herstelinstantie (DABM, art. 16.1.3, §1), een verzoek over de VCRO bij de gemeentelijke
   stedenbouwkundige inspecteur of de burgemeester (Omgevingshandhavingsbesluit, art. 13, §1). Zie *2a*
   en *2b*.
3. Hij **toetst de ontvankelijkheid**, met een lijst van de voorwaarden op het scherm:
   - **vormvoorwaarden** (Omgevingshandhavingsbesluit, art. 13, §2): de naam en de woonplaats van de
     verzoeker (of de maatschappelijke benaming en de zetel), eventueel de woonplaatskeuze bij een
     raadsman; de handtekening van de verzoeker of de raadsman, met een schriftelijke machtiging als de
     raadsman geen advocaat is; in voorkomend geval een inventaris van de overtuigingsstukken;
   - **inhoudelijke voorwaarden** (Kaderdecreet, art. 96): maakt het verzoek het misdrijf, de inbreuk of
     de normschending, de rechtstreekse schade (niet vereist voor een overheid of een vereniging volgens
     de wet van 12 januari 1993) en het nut van maatregelen aannemelijk, somt het de eerdere verzoeken
     over dezelfde schade op, en is het niet strijdig met bestaande beslissingen?
   - **niet bij meer dan één herstelinstantie ingediend** (art. 13, §1): anders is het onontvankelijk.

   Het systeem toont de handhavingsverzoeken die al bij hetzelfde stamdossier geregistreerd zijn: zolang
   niet definitief beslist is over een eerder verzoek voor dezelfde schade, kan de verzoeker geen nieuw
   verzoek indienen (art. 13, §3). Hij legt zijn oordeel en de motivering vast.
4. Ontvankelijk en een onderzoek nodig: het systeem maakt een taak om een **controle** te plannen
   (UC02), met het verzoek als aanleiding. De controle verloopt zoals elke andere (UC05–UC12).
5. Na de controle (T12 of T13) kiest de toezichthouder de **vastgestelde feiten** waarop het verzoek
   slaat. De verzoeker staat bij die feiten als **andere belanghebbende** (UC09; in het VHP in het
   handhavingsdossier via *Andere*), zodat hij later adressant kan zijn.
6. Hij laat het systeem een **maatregelendossier** met de **publieke schade** maken (UC17), met het
   verzoek als stuk van het type *Handhavingsverzoek* en de verzoeker als andere belanghebbende. De
   gemelde schade staat in de omschrijving van de publieke schade; ze valt vaak samen met het feit,
   maar niet altijd.
7. Hij maakt de **beslissing op handhavingsverzoek** op (UC18), met de verzoeker als adressant en het
   oordeel *ontvankelijk*. Ze volgt de documentketen (UC20–UC22); de kennisgeving aan de verzoeker
   volgt UC23. Wordt het verzoek ingewilligd, dan volgt in hetzelfde maatregelendossier een
   herstelprocedure, een herstelvordering of een andere beslissing (UC18, UC19). DBS registreert als
   onze eigen entiteit, die herstelinstantie is (beslisdocument, A14); is de toezichthouder zelf niet
   bevoegd, zie *7b*.
8. Het systeem sluit de aanleiding af zodra de beslissing op handhavingsverzoek in het VHP staat (T17)
   of het verzoek aan de herstelinstantie doorgegeven is.

## Alternatieve en uitzonderingsscenario's

- **2a. Niet bevoegd**: het verzoek is aan ons gericht, maar een andere instantie is bevoegd. De
  toezichthouder stuurt het zo snel mogelijk door naar de bevoegde herstelinstantie (art. 13, §1) en
  registreert de doorsturing als stuk; de aanleiding wordt doorgestuurd (zie *aanleiding* in de
  thesaurus). Voor ons volgt geen beslissing.
- **2b. Verzoek overgemaakt** door een gemeentelijke stedenbouwkundige inspecteur of de burgemeester,
  omdat een VCRO-verzoek past in de gewestelijke prioriteiten (art. 13, §1): de gewestelijke
  stedenbouwkundige inspecteur behandelt het verder vanaf stap 3.
- **2c. Gecombineerde schendingen** van milieuvoorschriften en de VCRO, door de verzoeker gemeld: de
  herstelinstantie die het verzoek ontvangt, betrekt de andere bevoegde herstelinstantie, en ze nemen
  samen een beslissing (art. 13, §1). Het systeem maakt een taak om de andere herstelinstantie te
  betrekken (UC92).
- **3a. Vormvoorwaarden niet vervuld**: de toezichthouder kan de verzoeker met een beveiligde zending
  vragen het verzoek te regulariseren (art. 13, §2). Het verzoek tot regularisatie is een stuk met een
  kennisgeving (UC23); de verzoeker regulariseert met een beveiligde zending binnen 7 dagen na de
  kennisgeving, en UC24 bewaakt die termijn. Na de regularisatie toetst hij opnieuw (stap 3); zonder
  regularisatie is het verzoek onontvankelijk (*3b*).
- **3b. Niet ontvankelijk of geen onderzoek nodig**: er volgt geen controle; de toezichthouder gaat
  meteen naar stap 5. Zonder vastgesteld feit kan in het VHP geen maatregelendossier gemaakt worden
  (`vastgesteldFeitIds` is verplicht); hoe een onontvankelijk verzoek dan geregistreerd wordt, is
  beslisdocument C7.
- **5a. Controle zonder schending** (T12): geen nieuw vastgesteld feit. Het verzoek wordt in de regel
  niet ingewilligd; voor het maatregelendossier geldt dezelfde vraag als in 3b (C7), tenzij er al een
  vastgesteld feit over dezelfde schade bestaat.
- **5b. Feit van een andere entiteit**: het verzoek slaat op een feit dat een andere inspectiedienst
  vaststelde. Het maatregelendossier mag naar feiten uit meerdere handhavingsdossiers verwijzen, als we
  er in het VHP toegang toe hebben (UC17, stap 1; beslisdocument C1).
- **7a. Een andere herstelinstantie is bevoegd** (andere organisatie: andere OVO-code of
  ondernemingsnummer, bv. een gemeente): de toezichthouder draagt het maatregelendossier met het verzoek over aan de
  bevoegde herstelinstantie (UC29, variant *zelf overdragen*). De herstelinstantie krijgt een
  notificatie; de beslissing op handhavingsverzoek verschijnt later als stuk bij de publieke schade
  (UC27).
- **7b. De toezichthouder is zelf niet bevoegd**: hij wijst de beslissing toe aan een bevoegde collega
  van de dienst; DBS controleert die bevoegdheid niet (beslisdocument, A14). Het VHP kent binnen de
  eigen entiteit geen overdracht en geen notificatie: het systeem maakt een taak voor die collega
  (UC92), met het maatregelendossier en de uiterste beslisdatum.
- **Termijn nadert of verstreken** zonder beslissing: UC24 toont het verzoek in de werkvoorraad en maakt
  een opvolgtaak.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T23 publieke schade vastgesteld** (met het verzoek als stuk) | UC18 beslissing op handhavingsverzoek (herstelinstantie) |
| taak voor de controle | UC02 controle plannen |
| overdracht aangeboden (7a) | UC27, UC29 |
| taak voor een bevoegde collega (7b) | UC93 |

## Gegevens

Handhavingsverzoek (aanleiding van de soort *handhavingsverzoek*: datum van kennisgeving, uiterste
beslisdatum, verzoeker, stuk), oordeel over de ontvankelijkheid met motivering, vastgestelde feiten,
maatregelendossier, publieke schade, beslissing op handhavingsverzoek (datum, ontvankelijk,
adressanten, stuk), overdracht.

## Regelgeving

- Kaderdecreet Vlaamse Handhaving, art. 96: het handhavingsverzoek, de voorwaarden voor de
  ontvankelijkheid, de inwilliging die de herstelinstantie verplicht een procedure te starten.
- Omgevingshandhavingsbesluit, art. 13, §1: indienen met een beveiligde zending bij de bevoegde
  herstelinstantie; doorsturen als het verzoek bij een onbevoegde instantie toekomt; onontvankelijk als
  het bij meer dan één bevoegde herstelinstantie ingediend is; een gezamenlijke beslissing bij
  gecombineerde schendingen.
- Omgevingshandhavingsbesluit, art. 13, §2: de vormvoorwaarden voor de ontvankelijkheid en de
  regularisatie binnen 7 dagen.
- Omgevingshandhavingsbesluit, art. 13, §3: de beslissing bereikt de verzoeker zo snel mogelijk en
  uiterlijk 60 dagen na de kennisgeving van het verzoek, met een beveiligde zending; geen nieuw verzoek
  voor dezelfde schade zolang niet definitief beslist is over een eerder.

## VHP

| Call | Gebruik |
|---|---|
| `POST /aansluiter/v1/maatregelendossiers` (`PostMaatregelendossierDto`: `vastgesteldFeitIds` verplicht) | maatregelendossier (UC17) |
| `POST /aansluiter/v1/publieke-schades` en `…/{publiekeSchadeId}/andere-belanghebbenden` | publieke schade met de verzoeker (UC17) |
| `POST …/publieke-schades/{publiekeSchadeId}/stukken` (`PostPubliekeSchadeStukDto`) | het verzoek, als stuk van het type `HANDHAVINGSVERZOEK` |
| `POST /aansluiter/v2/publieke-schade-beslissingen` (`beslissingOpHandhavingsverzoek`: `publiekeSchadeIds`, `adressantIds`, `datumBeslissing`, `ontvankelijk`, `stukId`) | beslissing op handhavingsverzoek, alleen als herstelinstantie; stuk van het type `BESLISSING_OP_HANDHAVINGSVERZOEK` (UC18, UC22) |
| `POST /aansluiter/v1/maatregelendossiers/{maatregelendossierId}/overdrachten` | 7a: overdracht (UC29) |

Het VHP weigert de beslissing als het verzoek niet met het juiste type bij de publieke schade staat.
Notificaties: *stuk toegevoegd aan herstel- en beveiligingsbeslissing* (beslissing op
handhavingsverzoek) en *aanvraag overdracht maatregelendossier* (UC27).

## Bron

VHP, e-learning *Handhavingsverzoeken* (dia's 4–19: scenario's 1, 2a en 2b, de verzoeker als andere
belanghebbende en adressant, alleen een herstelinstantie beslist); API van het VHP (`dossier-module.yaml`);
Omgevingshandhavingsbesluit, art. 13 (Codex, versie 03/12/2026); beslisdocument, A6. Afspraak van 15/12/2026: een eigen use case, omdat het handhavingsverzoek, anders
dan de andere aanleidingen, rechtstreeks naar het VHP gaat.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): C7.
