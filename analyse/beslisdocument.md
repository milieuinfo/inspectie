# Beslisdocument

## 0. Doel en werkwijze

Dit document is **de enige plaats voor open vragen en te nemen beslissingen** in dit project. De
werkdocumenten ([begrippenvoorstel](thesaurus-voorstel.md), [afstemming met het VHP](vhp-afstemming.md),
[use cases](use-cases.md), [validatie van de use cases](validatie-use-cases.md), [regelgevend kader](regelgevend-kader.md)) en de use cases in
`src/main/input/ucNN-…/usecase.md` beschrijven de stand van zaken en verwijzen hierheen met het
nummer van een punt (bv. *beslisdocument, A3*). Een nieuwe vraag komt hier, niet in een werkdocument.

Elk punt is een **uitgewerkt voorstel**, geen open vraag: we stellen zelf een antwoord voor, afgeleid
uit de regelgeving, de API van het VHP en de userflows, en de business bevestigt of stuurt bij. Een
punt zonder voorstel staat op *open*: daar ontbreekt informatie die alleen de business of het VHP
heeft.

| Status | Betekenis |
|---|---|
| *voorstel* | uitgewerkt, te bevestigen |
| *open* | geen voorstel: we missen informatie |
| *beslist* | bevestigd, met datum (deel E) |
| *deels beslist* | een deel is bevestigd; de statusregel zegt welk deel |
| *uitgesteld* | besproken, de keuze volgt later |
| *beantwoord* | een vraag aan het VHP, beantwoord uit zijn documentatie (bron en datum bij het punt) |
| *ingetrokken* | geen beslissing nodig; de reden staat bij het punt |

Na een beslissing: het punt gaat met datum naar deel E, de thesaurus, de werkdocumenten en de use
cases worden aangepast, en de afgewezen alternatieven blijven hier staan.

Dit document vervangt de vragenlijsten in het begrippenvoorstel (§5, §6), de afstemming met het VHP
(§5), de use cases (*Naar het beslisdocument* en de *Open vragen* per use case) en de review van de
thesaurus van 07/12/2026.

**Voorrang bij tegenstrijdigheid** (use cases, *Afspraken*): regelgeving > API van het VHP > beslissingen
hieronder > userflows.

**Bestaande databronnen eerst** (beslist op 16/12/2026): DBS dupliceert zo weinig mogelijk gegevens. Wat
al elders beheerd wordt (in het departement, het VHP, de KBO, de basisregisters, CSOR, …), wordt
opgehaald en geïntegreerd, met die bron als referentie; een eigen registratie in DBS komt er alleen als
er geen bron is. Elk voorstel hieronder zegt welke bron het gebruikt, of dat er geen is.

## 1. Overzicht

| Punt | Onderwerp | Status | Voor wie |
|---|---|---|---|
| A1 | Begin van een handhavingsdossier; dreigende schending en raadgeving | beslist (08/12/2026 en 16/12/2026) | business |
| A2 | Voortdurende inbreuk en correcties | beslist | business |
| A3 | Afsluiten van een handhavingsdossier | beslist (08/12/2026, 09/12/2026 en 16/12/2026) | business |
| A4 | Stamdossier: waaraan hangt het? | uitgesteld | business |
| A5 | Hoedanigheid en de klager | beslist (08/12/2026, 10/12/2026 en 16/12/2026) | business |
| A6 | Handhavingsverzoek als aanleiding | beslist (15/12/2026); het voorbehoud van A14 is opgeheven op 16/12/2026; eigen use case UC32 | business |
| A7 | Controleverslag: opmaken, opladen, GPBV-verslag | beslist | business |
| A8 | Ondertekening per soort bestuursdocument | beslist | business |
| A9 | Kennisgeving aan externe entiteiten via het VHP | beslist | business |
| A10 | Ontvangers en privacy | deels beslist (14/12/2026 en 16/12/2026): ontvangers en koppelen; de grondslag voor het INSZ is een voorstel aan de functionaris voor gegevensbescherming | business, functionaris voor gegevensbescherming |
| A11 | Planning en wettelijke termijnen | beslist (15/12/2026 en 16/12/2026); het ophalen van de risicoklassen uitgesteld tot UC84 | business |
| A12 | Beveiliging door de toezichthouder | ingetrokken (16/12/2026): volgt uit de regelgeving | business |
| A13 | Beslissing van het parket | beslist (16/12/2026) | business |
| A14 | Rol in het VHP: toezichthouder of herstelinstantie | beslist (16/12/2026) | business |
| A15 | Opvolging van de betaling van een dwangsom (Orafin) | uitgesteld | business en IT |
| A16 | Releaseplan bevestigen | voorstel | business |
| A17 | Inzage in dossiers en logging | deels beslist (16/12/2026): de inzage; de logging is een voorstel aan de functionaris voor gegevensbescherming | business, functionaris voor gegevensbescherming |
| A18 | Migratie bij de uitfasering | beslist (16/12/2026), behalve wat gemigreerd of gearchiveerd wordt: uitgesteld tot de uitfasering | business |
| A19 | Van themaspecifiek gegeven naar vastgesteld feit | beslist | business |
| B1–B23 | Praktische vragen uit de use cases | 7 met voorstel, 3 met voorstel en een open deel (B1, B5, B12), 8 open, 4 beslist (B11, B19, B20, B22), 1 uitgesteld (B23) | business |
| C1–C12 | Vragen aan het VHP | C1, C2, C3, C5 en C6 beantwoord uit de documentatie; C4, C7, C8, C9, C11 en C12 open; C10 ingetrokken | VHP |
| D1–D10 | Thesaurus en model | beslist (10/12/2026); bij D5 blijft de tabel van ELI naar Codex-artikel aan te leggen, bij D9 de keuze voor een codelijst in fase 2 | analyse (wijzelf) |
| D11 | Schrappingen: *gedraging* en acht VCRO-begrippen; inbreuk, misdrijf en normschending onder vastgesteld feit | voorstel (22/12/2026 en 23/12/2026); beslist (24/12/2026): de definitie van *exploitatie* (milieueffect mogelijk, niet vereist); open (24/12/2026): *stedenbouwkundige handeling* naast *exploitatie* laten bestaan of erin laten opgaan | analyse, ter bevestiging door de business |
| D12 | *Stuk* ruimer definiëren: ook mails, foto's, audio en video, niet alleen bewijs bij een feit | voorstel (23/12/2026) | analyse, ter bevestiging door de business |
| D13 | *Terreinobject* ruimer afbakenen: niet beperkt tot RIEPR of tot een exploitatie | deels beslist (23/12/2026): de afbakening, de definitie, de relaties en het beheer; open: of ook activiteiten eronder vallen | analyse (wijzelf) |
| D14 | *Actiepunt* aanscherpen: volgt uit vaststellingen, hangt aan het stamdossier, sluit altijd met een uitkomst | voorstel (23/12/2026) | analyse, ter bevestiging door de business |
| D15 | *Inspectietype* aanscherpen: onderwerp van een controle, met werkvormen; *thema* als nieuw begrip | voorstel (23/12/2026) | analyse, ter bevestiging door de business |
| D16 | *Analyseopdracht* aanscherpen: één monster, een of meer parameters; geen toetsing in DBS | voorstel (23/12/2026); uitgesteld: of een emissiepunt verplicht is | analyse, ter bevestiging door de business |
| E | Beslist | — | — |

---

## 2. Deel A: afbakening en werkprocessen (business)

### A1. Begin van een handhavingsdossier; dreigende schending en raadgeving

- **Vraag.** Met welk stuk begint een handhavingsdossier, en wat gebeurt er met een dreigende
  schending?
- **Voorstel.**
  - Een handhavingsdossier begint met **het eerste stuk over nieuwe feiten**: een waarschuwing, een
    aanvankelijk pv of een aanvankelijk verslag van vaststelling (UC15, UC16). Bij een waarschuwing
    gaan het feit, het dossier en het stuk `WAARSCHUWING` naar het VHP. Wordt de termijn genegeerd,
    dan komt het pv als **aanvankelijk** pv in hetzelfde dossier; stelt de overtreder zich binnen de
    termijn in regel, dan sluit het feit zonder pv.
  - Een **dreigende schending** is **geen soort vastgesteld feit**: ze is een bevinding in het
    controleverslag, zo nodig met een raadgeving (art. 10, §1). Ze krijgt geen dossier en gaat niet
    naar het VHP. Definitie (afgeleid): "toestand of gedraging waarbij een normschending, inbreuk of
    misdrijf dreigt, zonder dat ze al gepleegd is". Bij de vaststelling (UC09) blijft ze een mogelijk
    oordeel.
  - Een **schriftelijke raadgeving** naar het VHP opladen is **optioneel**: de toezichthouder beslist
    per raadgeving, zoals bij het controleverslag (A7). Wordt ze opgeladen, dan als los stuk
    (`SCHRIFTELIJKE_RAADGEVING`), zonder handhavingsdossier (UC14). In DBS staat opladen **standaard
    aan**: een opgeladen raadgeving toont later in het VHP dat er al gewaarschuwd werd, bv. als er toch
    een pv volgt. Voor milieu en ruimtelijke ordening is de elektronische opmaak van raadgevingen niet
    verplicht (Aansluitersbesluit, art. 1): het opladen is een keuze, geen plicht. De dreigende
    schending zelf gaat niet naar het VHP.
- **Waarom.** Het Kaderdecreet laat een waarschuwing *in de plaats van* een pv: "alleen een
  proces-verbaal of verslag van vaststelling […] als de termijn tot regularisatie […] wordt genegeerd"
  (art. 10, §2). Met "één dossier per aanvankelijk pv" heeft een schending die met een waarschuwing
  wordt afgehandeld geen dossier, terwijl elk vastgesteld feit in het VHP een `handhavingsdossierId`
  vraagt. De VHP-soort `CONTROLE_GEEN_SCHENDING` betekent letterlijk naleving: een dreigende schending
  die zo wordt doorgegeven, is in het VHP niet te onderscheiden van naleving, en ze zou een dossier
  vragen voor een controle zonder schending.
- **Afgewezen alternatieven.** *Dreigende schending doorgeven als `CONTROLE_GEEN_SCHENDING`*
  (beslissing van 02/12/2026): dubbelzinnig, en het vraagt een dossier. *Het dossier pas openen bij
  het pv*: dan staat een waarschuwing zonder dossier in het VHP, wat de API niet toelaat.
- **Gevolg.** Wijzigt de beslissingen van 02/12/2026 (E, *normschending … naleving*) en 03/12/2026
  (E, *één handhavingsdossier per aanvankelijk pv*). In de thesaurus vervalt de `skos:broadMatch` van
  *dreigende schending*. Het voorstel om *raadgeving*, *waarschuwing* en *aanmaning* begrippen te
  maken en de definitie van *bestuursdocument* aan te passen: zie D1 (beslist op 10/12/2026).
- **Bron.** Use cases, *Naar het beslisdocument* 1; UC14; review 07/12/2026, A1; bespreeklijst
  thesaurus 08/12/2026, K3 en punten 5–6; bespreking van 16/12/2026 (raadgeving naar het VHP).
- **Status:** beslist op 08/12/2026; de schriftelijke raadgeving naar het VHP beslist op 16/12/2026.

### A2. Voortdurende inbreuk en correcties

- **Vraag.** Is een inbreuk die bij een volgende controle nog steeds bestaat (bv. exploiteren zonder
  vergunning) een nieuw feit met een nieuw dossier, of de opvolging van het oude?
- **Voorstel.**
  - Zolang een feit niet ophoudt, is het **één vastgesteld feit**: navolgende pv's of verslagen
    komen in hetzelfde dossier. Meerdere vaststellingen, op verschillende tijdstippen, kunnen bij
    hetzelfde vastgesteld feit horen.
  - Een **nieuw feit** ontstaat pas als:
    - het feit stopte en opnieuw begint;
    - er een andere vermoedelijke overtreder is (bv. na een overname);
    - er al een beslissing is over het vorige feit.
  - Vóór het aanmaken van een dossier zoekt de applicatie in het VHP (`handhavingsdossiers/zoeken`)
    of er al een dossier over dezelfde feiten bestaat; dat maken we niet opnieuw aan. Die zoekactie
    vindt alleen dossiers waartoe we toegang hebben: onze eigen dossiers, en dossiers waaraan een
    andere entiteit (bv. de politie) ons toevoegde. Wordt een dossier van een andere entiteit buiten
    de applicatie gevonden (bv. in de handhavingsbibliotheek), dan vraagt de toezichthouder toegang
    aan of maakt hij een eigen dossier (C5, beslist op 10/12/2026).
  - **Een feit ligt vast vanaf het opmaken** van het pv of verslag van vaststelling (UC16), niet pas
    bij het opladen (15/12/2026, A19). Daarvoor kan het vrij gewijzigd worden. Komt een latere
    vaststelling bij hetzelfde feit tot een andere kwalificatie (eerst normschending, nu inbreuk), dan
    blijft de soort van het feit ongewijzigd: het nieuwe oordeel staat op de vaststelling en gaat als
    aanvullende inlichting in een navolgend pv of verslag van vaststelling.
  - **Correcties.** Alleen voor echte vergissingen (een typfout, een verkeerde datum) worden soort,
    omschrijving, datum en periode van een opgeladen feit met een wijziging verbeterd, niet voor een
    ander oordeel (15/12/2026). Staat een feit in het verkeerde dossier, dan wordt het verwijderd en opnieuw
    aangemaakt, alleen zolang er geen maatregelendossier aan hangt en het pv niet verstuurd is;
    anders volgt een navolgend pv. Voorstel (niet besproken): de applicatie bewaart de oude VHP-id in
    de historiek.
- **Waarom.** De API laat niet toe een feit naar een ander dossier te verplaatsen
  (`PutVastgesteldFeitDto` heeft geen `handhavingsdossierId`), en een dossier kan niet verwijderd,
  samengevoegd of gesplitst worden. Kiezen toezichthouders hier verschillend, dan lopen tellingen en
  recidive uiteen en ontstaat een tweede maatregelendossier voor dezelfde publieke schade.
- **Afgewezen alternatieven.** *Elke vaststelling een nieuw feit*: eenvoudig, maar dan krijgt één
  inbreuk evenveel dossiers als controles. *Geen nieuw feit zolang het dossier open is* (eerste
  voorstel): dan hangt wat een feit is af van de toestand van het dossier, niet van het feit zelf.
  *Elke fout verbeteren door verwijderen en opnieuw aanmaken*: overbodig voor wat met een wijziging
  kan, en niet meer mogelijk zodra een maatregelendossier of een verstuurd pv eraan hangt.
- **Gevolg.** Verfijnt de beslissing van 03/12/2026 (E, *nieuwe feiten altijd in een aanvankelijk
  stuk*): een feit dat nog loopt, is geen nieuw feit. UC16 en UC09 krijgen een stap *bestaand dossier
  zoeken*, uitgewerkt na C5 (10/12/2026). Eén vastgesteld feit met meerdere vaststellingen:
  zie D3.
- **Bron.** Review 07/12/2026, A4; bespreeklijst thesaurus 08/12/2026, K4 en punten 8, 9 en 13.
- **Status:** beslist op 08/12/2026; vergrendeling en correcties verstrengd op 15/12/2026 (A19).

### A3. Afsluiten van een handhavingsdossier

- **Vraag.** Wanneer is een vastgesteld feit afgehandeld, wie sluit het dossier, en kan het weer open?
- **Beslissing.**
  - Per vastgesteld feit **twee sporen**, elk met een eigen afsluiting:
    - *sanctie*: een definitieve beslissing over het feit; verval van de mogelijkheid tot een
      bestuurlijke sanctie na 5 jaar (misdrijf) of 3 jaar (inbreuk), te rekenen vanaf de afsluiting van
      het pv (misdrijf) of van het pv of verslag van vaststelling (inbreuk), gestuit door daden van
      onderzoek of vervolging en voor een misdrijf geschorst tot ten hoogste één jaar (Kaderdecreet,
      art. 35); of regularisatie binnen de termijn van een waarschuwing;
    - *herstel*: de vaststelling dat er geen publieke schade is, een attest, overdracht, of
      verjaring (art. 50).
  - Een feit is afgehandeld als beide sporen afgesloten zijn. Een sepot sluit niets: het bestuurlijk
    sepot is voorlopig en herroepbaar (Kaderdecreet, art. 2, 8°).
  - Als alle feiten afgehandeld zijn, **stelt de applicatie voor** het dossier te sluiten, in de
    werkvoorraad van de **behandelaar van het dossier** (UC94); die bevestigt. De behandelaar kan het
    dossier ook **manueel** sluiten, met een verplichte reden, als niet over elk feit een beslissing
    terug te vinden is (bv. een beslissing van het parket die ons niet bereikte, A13). De HHM krijgt
    telkens een melding (16/12/2026).
  - **Heropenen**: de **HHM** kan een gesloten dossier heropenen, met een verplichte reden, bv. als een
    sepot herroepen wordt of als er na het sluiten nog een stap nodig is. Nieuwe feiten openen een
    nieuw dossier (16/12/2026).
  - **Een beslissing op een gesloten dossier** (via het VHP, UC27, of manueel, UC30): het dossier blijft
    gesloten; de beslissing komt bij het feit en de behandelaar krijgt een taak om ze te beoordelen
    (zoals bij A13). Alleen als er nog iets moet gebeuren, heropent de HHM het dossier (16/12/2026).
- **Waarom.** T25 (use cases) noemde "herstel nagegaan, definitieve beslissing of sepot": dat sluit te
  vroeg af, want een sepot is herroepbaar en zegt niets over het herstel, en zonder beslissing van
  het parket sluit een dossier nooit. Het VHP kent geen status of einddatum voor een dossier: afsluiten
  en heropenen bestaan alleen bij ons. De behandelaar kent de feiten het best en beoordeelt al de
  beslissing van het parket (A13); omdat hij bevestigt, hoeft een automatische afsluiting nooit
  teruggedraaid te worden (vraag bij UC28). Heropenen is nodig omdat een sepot herroepbaar is en een
  beslissing na een manuele afsluiting bij hetzelfde feit en hetzelfde `handhavingsdossierId` hoort: een
  nieuw dossier past daar niet.
- **Afgewezen alternatieven.** *Volledig automatisch sluiten*: een vergissing van het systeem is dan
  niet te zien. *Een sepot sluit het spoor sanctie* (eerste voorstel): het bestuurlijk sepot is
  voorlopig en herroepbaar. *De HHM bevestigt het afsluiten* (voorstel tot 16/12/2026): de behandelaar
  kent het dossier beter. *Nooit heropenen* (voorstel tot 16/12/2026). *Automatisch heropenen bij een
  nieuwe beslissing*: niets gebeurt vanzelf (A13).
- **Gevolg.** UC28 (actor, heropenen: T26 → T25), UC27, UC30, UC94; UC24 bewaakt de verval- en
  verjaringstermijnen (A11).
- **Bron.** Use cases, *Naar het beslisdocument* 3; UC28; review 07/12/2026, A4; bespreeklijst
  thesaurus 08/12/2026, punt 12; bespreking van 16/12/2026.
- **Status:** beslist op 08/12/2026; het manueel sluiten met een verplichte reden op 09/12/2026; wie
  bevestigt, het heropenen en een beslissing op een gesloten dossier op 16/12/2026.

### A4. Stamdossier: waaraan hangt het?

- **Vraag.** Bundelt een stamdossier de gegevens over één exploitant, of over één exploitatie?
- **Voorstel.** Een stamdossier per **voorwerp van toezicht**: de exploitatie waar er een is, anders
  de persoon of het perceel (zoals UC01 al toelaat). De exploitant is aan de exploitatie gekoppeld met
  een periode; een overzicht per exploitant wordt afgeleid. Een aanleiding kan bestaan zonder gekende
  exploitatie (bv. een geurklacht zonder gekende bron).
- **Waarom.** Risicoklasse, controle en vergunning hangen aan de exploitatie, en de wettelijke
  planning gebeurt per installatie of inrichting (Omgevingshandhavingsbesluit, bijlage 5, art. 4;
  samenwerkingsakkoord Seveso, art. 2, 1°). Met een stamdossier per exploitant blijft na een
  overname de opvolging bij de vorige exploitant, staat bij een groep met tien vestigingen alles door
  elkaar, en past toezicht op wie geen exploitant is (een erkend laboratorium) nergens.
- **Afgewezen alternatief.** *Per exploitant* (huidige definitie in de thesaurus): zie hierboven.
- **Gevolg.** Definitie van *stamdossier* in de thesaurus; het is een eigen soort dossier (D8,
  beslist 08/12/2026).
- **Bron.** Review 07/12/2026, A2; UC01; bespreeklijst thesaurus 08/12/2026, K2 en punt 7.
- **Tweede voorstel** (bespreeklijst, K2): een stamdossier per ingedeelde inrichting of activiteit
  (met het inrichtingsnummer), en bij toezicht op erkenningen per erkenning; opeenvolgende
  exploitanten hangen eraan, elk met een periode, en een overzicht per exploitant of groep wordt
  afgeleid.
- **Status:** uitgesteld op 08/12/2026: de keuze tussen beide voorstellen volgt later. Wel beslist
  (punt 7, zie D8 en E): het stamdossier is een eigen soort dossier dat nooit sluit, en een klacht
  zonder gekende bron bestaat zonder stamdossier en wordt later gekoppeld.

### A5. Hoedanigheid en de klager

- **Vraag.** Hoe houden we de VHP-rol en de hoedanigheid van een belanghebbende uit elkaar, en wat
  gebeurt er met de identiteit van een klager?
- **Voorstel.**
  - Twee aparte lijsten: de **VHP-rol** (vermoedelijke overtreder, parket, andere belanghebbende, …)
    en de **hoedanigheid** (eigenaar, architect, bedrijfsleider, exploitant, vergunninghouder, …).
    Een belanghebbende krijgt per feit één VHP-rol en nul of meer hoedanigheden.
  - Alle hoedanigheden worden als hoedanigheid gedefinieerd ("hoedanigheid van een belanghebbende
    die …"), niet als persoon. *Vermoedelijke overtreder* en *andere belanghebbende* worden als rol
    gedefinieerd ("rol van een belanghebbende die …"). *Eigenaar* komt onder *houder van een recht
    op het goed*.
  - De **klager** blijft in DBS, bij de aanleiding (UC01), en gaat niet naar het VHP. Is hij zelf bij
    een feit betrokken (bv. als eigenaar of vermoedelijke overtreder), dan gaat hij als belanghebbende
    met die rol en hoedanigheid, nooit als *klager*. Een verzoeker bij een handhavingsverzoek is wel een
    partij (UC32). In DBS ziet iedereen van de entiteit de klager, zoals de rest van het dossier, en de
    raadpleging wordt gelogd (A17); DBS zet hem nooit uit zichzelf in een bestuursdocument (16/12/2026).
  - In de thesaurus is *klager* geen hoedanigheid meer, maar de persoon of organisatie die een klacht
    indient (16/12/2026).
- **Waarom.** Nu staan eigenaar, klager en de andere *onder* de VHP-rol *andere belanghebbende*: een
  eigenaar die zelf vermoedelijk overtreder is, verliest dan zijn hoedanigheid. Een klager als andere
  belanghebbende zou zijn identiteit in het VHP zetten, zichtbaar voor alle partijen, ook de
  overtreder; het VHP heeft hem niet nodig om een feit of maatregel te behandelen (AVG, art. 5, lid 1,
  c: minimale gegevensverwerking). Het VHP kent geen rol *klager* of *melder*; het Kaderdecreet zegt
  niets over de vertrouwelijkheid van een klager.
- **Afgewezen alternatief.** *Alle hoedanigheden als rol definiëren* ("rol van een belanghebbende
  die …", eerste voorstel): dat mengt opnieuw rol en hoedanigheid, die op 08/12/2026 apart gehouden
  zijn. *De klager altijd als andere belanghebbende naar het VHP*, of *per geval*: zijn identiteit
  wordt zichtbaar voor de overtreder. *Inzage in de klager alleen voor wie de aanleiding behandelt en
  de HHM*: wijkt af van A17 zonder reden die de business kent.
- **Gevolg.** Vervangt de beslissing van 03/12/2026 over hoedanigheden (E). Definities in de
  thesaurus aanpassen (D6); *klager* herdefinieerd (16/12/2026). UC01.
- **Bron.** Review 07/12/2026, A3; bespreeklijst thesaurus 08/12/2026, punten 14–18; bespreking van
  16/12/2026 (de klager).
- **Status:** de eerste bullet is beslist op 08/12/2026: de belanghebbende is de persoon of
  organisatie; de VHP-rol is per feit precies één waarde uit de VHP-lijst, zonder eigen lijst; de
  hoedanigheid is een eigen lijst met 0..n waarden per betrokkenheid, ook bij een vermoedelijke
  overtreder. De definities zijn beslist op 10/12/2026 (D6). De klager is beslist op 16/12/2026.

### A6. Handhavingsverzoek als aanleiding

- **Vraag.** Hoe registreren we een handhavingsverzoek?
- **Voorstel.** *Handhavingsverzoek* wordt een soort aanleiding, naast *volgens planning*, *klacht*,
  *melding* en *incident*, met de wettelijke definitie (Kaderdecreet, art. 96). De beslissing moet de
  verzoeker uiterlijk 60 dagen na de kennisgeving van het verzoek bereiken (Omgevingshandhavingsbesluit,
  art. 13, §3); bij het registreren legt de applicatie die datum vast, en UC24 bewaakt de termijn.
- **Waarom.** Een handhavingsverzoek heeft eigen voorwaarden voor ontvankelijkheid, een
  beslistermijn, een eigen beslissing in het VHP en een plaats in het maatregelenregister. Als klacht
  geregistreerd wordt de termijn niet opgevolgd.
- **Gevolg.** Nieuw begrip in de thesaurus (opgenomen op 10/12/2026, met de definitie uit art. 96;
  als soort aanleiding pas na de beslissing over dit punt); UC01 en UC24 aanvullen. De andere punten over de
  aanleiding uit de review zijn verwerkt op 08/12/2026 (soort, meerdere aanleidingen per controle,
  *geplande controle* geschrapt).
- **Beslissing.** Goedgekeurd, met een voorwaarde: de beslistermijn van 60 dagen, de beslissing over
  de ontvankelijkheid en de doorgifte van de *beslissing op handhavingsverzoek* aan het VHP gelden
  alleen als de toezichthouder herstelinstantie is (A14). Is hij dat niet, dan blijft het
  handhavingsverzoek een soort aanleiding die tot een controle kan leiden; de beslissing erover ligt
  bij de bevoegde herstelinstantie.
- **Bijgestuurd (15/12/2026), na de e-learning *Handhavingsverzoeken* van het VHP.** Anders dan de andere
  aanleidingen gaat een handhavingsverzoek rechtstreeks naar het VHP: als stuk van het type
  *Handhavingsverzoek* bij de publieke schade in een maatregelendossier, met de verzoeker als andere
  belanghebbende en later als adressant; de beslissing wordt gepubliceerd in het maatregelenregister.
  Ook een inspectiedienst geeft het verzoek in het VHP in; alleen de beslissing is voorbehouden aan de
  herstelinstantie. Is die een andere organisatie, dan draagt de inspectiedienst het maatregelendossier
  over; is het dezelfde organisatie (zelfde OVO-code), dan kent het VHP geen overdracht en geen
  notificatie, en informeert de inspectiedienst de herstelinstantie buiten het VHP. De voorwaarde
  hierboven ("anders alleen een aanleiding") is daarmee te eng. De behandeling van registratie tot
  beslissing wordt een eigen use case, **UC32 Handhavingsverzoek behandelen**; UC01 registreert het
  verzoek als soort aanleiding.
- **Na A14 (16/12/2026).** Onze dienst is herstelinstantie: de beslistermijn van 60 dagen, de
  beslissing over de ontvankelijkheid en de doorgifte van de beslissing gelden voor de dienst. Is de
  toezichthouder zelf niet bevoegd, dan wijst hij de beslissing toe aan een bevoegde collega (UC32, 7b);
  is een andere herstelinstantie bevoegd, dan stuurt hij het verzoek door (UC32, 2a) of draagt hij het
  maatregelendossier over (UC32, 7a).
- **Bron.** Review 07/12/2026, B4; VHP, e-learning *Handhavingsverzoeken* (dia's 4–19).
- **Status:** beslist (15/12/2026); bijgestuurd dezelfde dag (UC32); het voorbehoud van A14 is
  opgeheven op 16/12/2026.

### A7. Controleverslag: opmaken, opladen, GPBV-verslag

- **Vraag.** Wanneer wordt een controleverslag opgemaakt en opgeladen, en wie beslist dat?
- **Voorstel.**
  - Opmaken en opladen zijn **optioneel**; de toezichthouder (TH1) beslist. Een opgeladen
    controleverslag is een los stuk, zonder handhavingsdossier. In DBS staat opladen **standaard uit**,
    behalve voor een verslag dat we verplicht moeten bezorgen, zoals het GPBV-verslag hieronder: daar
    staat het standaard aan (16/12/2026).
  - Uitzondering: na **elk bezoek aan een GPBV-installatie** is een verslag verplicht, ook als er een
    pv volgt, binnen 60 dagen aan de exploitant en binnen 4 maanden openbaar
    (Omgevingshandhavingsbesluit, bijlage 5, art. 7). De applicatie maakt daarvoor een taak met
    termijn.
- **Waarom.** Art. 9, §2 maakt het controleverslag optioneel; art. 4, §1, 2° noemt het bij de
  documenten van het digitaal klassement. De beslissing van 02/12/2026 en de userflow lieten het
  buiten het VHP.
- **Gevolg.** Wijzigt de beslissing van 02/12/2026 (E, 02/12/2026, *normschending … naleving*: naleving
  alleen in het controleverslag, dat niet werd doorgegeven). UC13 aanpassen.
- **Bron.** Use cases, *Naar het beslisdocument* 2; UC13; review 07/12/2026, B7.
- **Status:** beslist op 09/12/2026 (afspraak met de business, UC13); de standaard voor het opladen
  beslist op 16/12/2026.

### A8. Ondertekening per soort bestuursdocument

- **Voorstel.** Zoals de tabel *Bestuursdocumenten: wie leest na, wie ondertekent, wat gaat naar het
  VHP* in de [use cases](use-cases.md): controleverslag en schriftelijke raadgeving zonder nalezing,
  getekend door TH1 (of TH2); alle andere soorten nagelezen door de HHM en getekend door TH1 (of TH2)
  en daarna de HHM. Elk bestuursdocument wordt gekwalificeerd elektronisch ondertekend (Kaderdecreet,
  art. 4, §1). Voor raadgevingen, waarschuwingen en controleverslagen is dat geen verplichting
  (Aansluitersbesluit, art. 1) maar een keuze van de inspectie.
- **Bron.** Use cases, *Naar het beslisdocument* 4; UC20, UC21.
- **Status:** beslist op 09/12/2026 (afspraak met de business, UC20 en UC21).

### A9. Kennisgeving aan externe entiteiten via het VHP

- **Voorstel.** Ook externe entiteiten (andere overheidsdiensten) krijgen de kennisgeving via het VHP.
  Elke ontvanger staat daarvoor als belanghebbende in het VHP (een overheidsdienst met OVO-code), maar
  wordt niet aan het vastgesteld feit gekoppeld.
- **Waarom.** De userflow zei dat het VHP niet naar externe entiteiten verstuurt; de API laat het wel
  toe voor wie als belanghebbende geregistreerd is. Eén kanaal voor alle kennisgevingen houdt de
  opvolging per ontvanger (Kaderdecreet, art. 7) op één plaats.
- **Bron.** Use cases, *Naar het beslisdocument* 5; UC23.
- **Status:** beslist op 09/12/2026 (afspraak met de business, UC23).

### A10. Ontvangers en privacy

- **Voorstel.** Een belanghebbende ontvangt een stuk alleen als hij betrokken is bij minstens één
  vastgesteld feit in dat stuk. Bij een erkenning kan één controle zo meerdere pv's en
  handhavingsdossiers opleveren (bij ketentoezicht is elk transport een eigen controle, B22). Overheden vallen buiten die regel. Een stuk zonder feiten
  (controleverslag, raadgeving) gaat naar de exploitant van de gecontroleerde exploitatie.
- **Verplichte en voorgestelde ontvangers** (UC23). De applicatie stelt de ontvangers voor uit de soort
  van het stuk, allemaal aangevinkt. Wie de regelgeving oplegt, kan niet uitgevinkt worden: parket en
  beboetingsinstantie bij een pv, de beboetingsinstantie bij een verslag van vaststelling (Kaderdecreet,
  art. 9, §2), de herstelinstantie als die niet wijzelf zijn en er mogelijk maatregelen nodig zijn
  (art. 9, §5), de adressanten van een waarschuwing of beslissing, de exploitant bij een GPBV-verslag.
  De andere, ook het afschrift van een pv of verslag van vaststelling aan de overtreder (art. 9, §4),
  kan de toezichthouder uitvinken; zijn ze allemaal uitgevinkt, dan gaat er geen kennisgeving uit.
- **Koppelen van ingelezen dossiers** (UC31), beslist op 16/12/2026. Behalve op ondernemingsnummer en
  capakey koppelt DBS een belanghebbende, in deze volgorde:
  1. **op INSZ**, zodra de functionaris voor gegevensbescherming bevestigt dat we het rijksregister- of
     BIS-nummer mogen gebruiken;
  2. **op het `belanghebbendeId` van het VHP**: DBS bewaart bij elke belanghebbende de VHP-id (als
     identificator). Kent DBS de VHP-id van een belanghebbende in een ingelezen dossier al (doorgegeven
     of eerder ingelezen), dan koppelt het automatisch. Dat werkt ook zolang het INSZ niet gebruikt mag
     worden, en voor buitenlandse belanghebbenden zonder INSZ;
  3. anders koppelt de gebruiker **één keer manueel** (UC96); daarna kent DBS de VHP-id.
  
  **Nooit op naam.** Het INSZ staat niet op het scherm: DBS gebruikt het alleen om te koppelen en om
  door te geven aan het VHP; op het scherm staan naam, geboortedatum en adres (AVG, art. 5, lid 1, c;
  ook het Kaderdecreet laat het rijksregisternummer weg uit de afgeleide van een bestuursdocument,
  art. 4).
- **Voorstel aan de functionaris voor gegevensbescherming** (16/12/2026): de grondslag om het rijksregister-
  of BIS-nummer te gebruiken. Het gebruik ervan is geregeld in de Rijksregisterwet (8 augustus 1983) en
  vraagt een machtiging of wettelijke grondslag; of onze entiteit die heeft (bv. via een toegang tot
  het Rijksregister of MAGDA), is niet nagegaan. Op te nemen in de DPIA en het verwerkingsregister
  (V16), samen met A17. Het VHP zelf identificeert een natuurlijke persoon met het INSZ
  (`natuurlijkPersoon.insz`), en het bestuurlijk sanctieregister bevat het (Kaderdecreet, art. 78).
- **Afgewezen alternatieven (koppelen).** *Koppelen op naam en adres*: waardeloos (homoniemen,
  schrijfwijzen). *Nooit op INSZ*. *Het INSZ bewaren zonder erop te koppelen*. *Het INSZ tonen aan
  iedereen van de entiteit*.
- **Bron.** Use cases, *Naar het beslisdocument* 6; UC16, UC23, UC31; toets van UC20–UC24, 14/12/2026;
  bespreking van 16/12/2026 (koppelen).
- **Status:** de regel voor ontvangers en de verplichte en voorgestelde ontvangers beslist op 14/12/2026
  (deel E); het koppelen beslist op 16/12/2026; de grondslag voor het INSZ is een voorstel aan de
  functionaris voor gegevensbescherming.

### A11. Planning en wettelijke termijnen

- **Vraag.** Hoe ondersteunt de applicatie de wettelijke planning en termijnen?
- **Voorstel.**
  - De wettelijke termen worden begrippen: *controleplan* en *programma voor routinematige controles*
    (GPBV; Omgevingshandhavingsbesluit, bijlage 5, art. 3 en 4), *inspectieplan* (Seveso;
    samenwerkingsakkoord, art. 33) en *ernstige schending* (die een bijkomend bezoek binnen 6 maanden
    vraagt).
  - De **risicoklasse** krijgt een waardelijst en een geldigheidsperiode, zodat achteraf blijkt welke
    bezoekfrequentie gold (om de 1 tot 3 jaar, naargelang het risico).
  - Een **wettelijke termijn** is een regel met een startgebeurtenis, een duur en een rechtsgrond.
    UC24 maakt er automatisch taken uit:

    | Termijn | Bron |
    |---|---|
    | verslag binnen 60 dagen aan de exploitant, openbaar binnen 4 maanden | Omgevingshandhavingsbesluit, bijlage 5, art. 7 |
    | mondelinge beveiligingsbeslissing: binnen 5 werkdagen schriftelijk bevestigd | Kaderdecreet, art. 67, §1 |
    | beveiligingsbeslissing van een toezichthouder: vervalt na 14 dagen zonder bekrachtiging door een herstelinstantie (zie A12, A14) | Kaderdecreet, art. 67, §2 |
    | bekrachtigingsbeslissing: afschrift aan de adressanten binnen 2 werkdagen | Kaderdecreet, art. 67, §2 |
    | beroep bij het Handhavingscollege: 45 dagen na de kennisgeving | Kaderdecreet, art. 102/2 |
    | verval van de bestuurlijke sanctie: 5 jaar (misdrijf), 3 jaar (inbreuk), vanaf de afsluiting van het pv of verslag van vaststelling; stuiting en schorsing mogelijk | Kaderdecreet, art. 35 |
    | verjaring herstel | Kaderdecreet, art. 50 |
    | beslissing op een handhavingsverzoek: 60 dagen | Omgevingshandhavingsbesluit, art. 13 |

- **Beslissing (15/12/2026).** Goedgekeurd, getoetst aan de tekst van het Omgevingshandhavingsbesluit
  en het Seveso-samenwerkingsakkoord, met deze aanpassingen:
  - **Plan en programma's later in de applicatie.** *Controleplan*, *inspectieplan* en *programma voor
    routinematige controles* worden begrippen (opgenomen in de thesaurus). Ze worden nu buiten de
    applicatie opgemaakt en een aanleiding *volgens planning* verwijst ernaar, maar het doel is ze later
    in de applicatie te beheren, met de risicoklasse per exploitatie en een voorstel van de volgende
    routinematige controle: **UC84** in het releaseplan, onder *Later*.
  - **Ernstige schending** is een kenmerk van een vastgesteld feit bij een GPBV-installatie (Seveso:
    *belangrijk geval van niet-naleving*, art. 33, §8), geen oordeel naast de vijf van A19; UC24 maakt
    er een opvolgtaak uit voor een bezoek binnen zes maanden (UC09).
  - **Bijkomende termijnen** in UC24: beroep tegen een bestuurlijke herstelbeslissing binnen 20 dagen
    (Omgevingshandhavingsbesluit, art. 14), de conclusies van een Seveso-controle binnen vier maanden
    (art. 33, §7), de aanvullende Seveso-controle binnen zes maanden (art. 33, §8); de controle binnen
    vier jaar na nieuwe BBT-conclusies (bijlage 5, art. 4) komt met UC84. De 60 dagen voor een
    handhavingsverzoek staan in art. 13, §3 (nagekeken).
  - **Risicoklasse (16/12/2026):** DBS houdt geen eigen waardelijst bij. De risicoklassen worden al in
    het departement beheerd, in **twee lijsten**: één voor GPBV (systematische evaluatie van de
    milieurisico's, Omgevingshandhavingsbesluit, bijlage 5, art. 4) en één voor Seveso (systematische
    beoordeling van de gevaren, samenwerkingsakkoord, art. 33). Bij UC84 worden ze opgehaald en
    samengevoegd (V28); het team gaat na of en hoe dat kan. Tot dan staan ze in de plannen buiten DBS.
    *Afgewezen:* een eigen lijst in DBS (duplicatie); één lijst voor beide (twee methodes).
- **Bron.** Review 07/12/2026, B7; Omgevingshandhavingsbesluit, bijlage 5, art. 3 en 4, art. 13 en 14
  (Codex, versie 03/12/2026); Seveso-samenwerkingsakkoord, art. 33 (Justel, opgehaald 03/12/2026).
- **Status:** beslist (15/12/2026); de risicoklasse beslist op 16/12/2026; welke bron en hoe ophalen,
  uitgesteld tot UC84.

### A12. Beveiliging door de toezichthouder

- **Vraag.** Welke beveiligingsbeslissingen neemt de toezichthouder zelf, en hoe volgt de applicatie
  ze op?
- **Voorstel.**
  - *Bestuursdwang* is ook een vorm van de beveiligingsbeslissing, naast het *bestuurlijk
    beveiligingsbevel* (Kaderdecreet, art. 65, §1 en §3); in die vorm mag de toezichthouder ze zelf
    toepassen (§2). Het VHP vraagt daarvoor de verplichte boolean `bestuursdwang`.
  - Een mondelinge beslissing wordt binnen 5 werkdagen schriftelijk bevestigd (art. 67, §1).
  - Een beveiligingsbeslissing **van een toezichthouder** vervalt als een bevoegde herstelinstantie ze
    niet binnen 14 dagen **bekrachtigt** (art. 67, §2). Dat geldt voor elke beveiligingsbeslissing
    van een toezichthouder, niet alleen voor een mondelinge. Wie zelf ook herstelinstantie is, neemt de
    beslissing als herstelinstantie en hoeft niet te bekrachtigen (VHP-training *invoeren van
    maatregelen*, dia 74). Of dat voor al onze toezichthouders geldt: A14. Beide termijnen bewaakt UC24
    (A11).
  - Wie de beslissing krijgt, wordt vooraf gehoord, tenzij de spoed dat verhindert (art. 67, §1). In
    het VHP wordt dat een hoorzitting bij de beveiligingsbeslissing, ook als het horen ter plaatse
    gebeurde.
  - Het *stakingsbevel* (VCRO, oude dossiers) heeft als opvolger het bestuurlijk beveiligingsbevel.
- **Maatregel zonder schending.** DABM art. 16.1.4 laat een beveiligingsmaatregel toe bij een
  aanzienlijk risico "ongeacht of er een misdrijf, inbreuk of een normschending bestaat of dreigt". Dat
  past niet in de keten *vastgesteld feit → maatregelendossier* van het VHP. Buiten scope tot het VHP
  zegt hoe zo'n beslissing geregistreerd wordt; de vraag staat volledig in C4.
- **Afgewezen lezing.** *Alleen een mondelinge beslissing vervalt zonder bekrachtiging* (eerste
  versie van dit punt): art. 67, §2 gaat over elke beveiligingsbeslissing van een toezichthouder.
- **Gevolg.** Begrippen *beveiligingsbevel* en *bekrachtiging* in de thesaurus (opgenomen op
  10/12/2026); UC18 aangevuld; een ontvangen beslissing bekrachtigen: UC29.
- **Bron.** Review van de thesaurus van 07/12/2026, B1 (een opmerking over de volledigheid van de
  thesaurus, geen vraag van de business); Kaderdecreet, art. 67; VHP-training *invoeren van
  maatregelen* (dia's 53, 61, 71, 74).
- **Status:** ingetrokken op 16/12/2026. Er valt niets te kiezen: de regels hierboven volgen uit het
  Kaderdecreet en zijn verwerkt in de thesaurus, UC18, UC24 en UC29. DBS ondersteunt elke soort
  beslissing die het VHP kent (use cases, *Afspraken* A3). Wie bekrachtigt en hoe: A14. De maatregel
  zonder schending: C4.

### A13. Beslissing van het parket

- **Vraag.** Wil de toezichthouder de beslissing van het parket over een vastgesteld feit zien, en
  waar komt die vandaan?
- **Achtergrond.** Een *handhavingsbeslissing* heeft sinds 10/12/2026 de betekenis van het VHP (D6):
  een bestuurlijke vervolging, een (bestuurlijk) sepot of een opsporingsonderzoek kan alleen een
  beboetingsinstantie invoeren, een onmiddellijke inning alleen een inspectiedienst (VHP-documentatie,
  post Handhavingsbeslissing, geraadpleegd op 10/12/2026). Het parket voert er geen in. Het domeinmodel
  noemt de entiteit *beslissing parket* (beslissing, datum kennisgeving, commentaar; aan een vastgesteld
  feit en een taak). Het parket beslist of het een misdrijf strafrechtelijk afhandelt of seponeert
  (Kaderdecreet, art. 38). Het VHP heeft daarvoor een type bestuursdocument *beslissingsfiche parket*
  (`BESLISSINGSFICHE_PARKET`) en meldt een stuk bij een van onze feiten met de notificatie
  `STUK_TOEGEVOEGD_AAN_VASTGESTELD_FEIT` (API release R115). Wie zo'n fiche mag toevoegen, zegt de API
  niet (C12); het parket zet zijn beslissingen nu nog niet in het VHP.
- **Beslissing.**
  - **Via het VHP, automatisch.** Zet het parket een beslissingsfiche bij een vastgesteld feit van ons,
    dan verwerkt UC27 de notificatie en toont DBS de beslissing bij het feit en het handhavingsdossier.
  - **Manueel, via een ander kanaal** (mail, post), zolang ze niet in het VHP staat: de toezichthouder
    registreert ze als extern stuk bij het feit (UC30), met de datum van kennisgeving en een commentaar,
    en beoordeelt ze meteen. DBS bewaart het stuk intern tot C12 beantwoord is.
  - **Koppelen zonder overhead.** Komt een beslissingsfiche via het VHP binnen bij een feit met precies
    één manueel geregistreerde beslissing van het parket zonder koppeling, dan vervangt het VHP-stuk het
    eigen stuk automatisch, met behoud van het commentaar; hooguit een melding, geen taak. Alleen bij
    twijfel (meerdere manuele beslissingen zonder koppeling, of de fiche bij een ander feit van het
    dossier) kiest de gebruiker.
  - **Taak *beslissing van het parket beoordelen*,** alleen voor een beslissing die nieuw via het VHP
    binnenkomt, voor de **behandelaar van het dossier** (door te geven, UC92): de beslissing lezen,
    beoordelen of het spoor *sanctie* gesloten is (DBS stelt het afsluiten voor, A3) en of er voor ons
    een stap volgt.
  - **Niets automatisch afgesloten:** de fiche is een document; DBS kan er niet uit afleiden of de
    beslissing definitief is.
  - **Geen lijst van soorten** beslissingen van het parket: DBS bewaart het stuk, de datum van
    kennisgeving en het commentaar. Een lijst komt er pas als de business ze aanlevert.
  - **Thesaurus:** een eigen begrip *beslissing van het parket* (definitie afgeleid uit art. 38), met
    een `relatedMatch` naar het VHP-type: het begrip is de beslissing, het VHP-type het document (zoals
    bij *bekrachtiging*).
- **Afgewezen alternatieven.** *De beslissing als handhavingsbeslissing* (het parket voert die niet in,
  D6). *Alleen een stuk zoals elk ander* (eerste voorstel): de beslissing bepaalt of het spoor sanctie
  sluit, en het VHP heeft er een eigen type voor. *Het spoor sanctie automatisch sluiten*. *Elke
  koppeling laten bevestigen*: te veel overhead. *Een lijst van soorten*: geen bron.
- **Gevolg.** UC27, UC28, UC30; begrip in de thesaurus; C12.
- **Bron.** D6, 10/12/2026; Kaderdecreet, art. 38; VHP-API (`TypeBestuursdocumentEnumV3`,
  `TypeNotificatieEnum`, release R115); domeinmodel (*beslissing parket*); bespreking van 16/12/2026.
- **Status:** beslist op 16/12/2026.

### A14. Rol in het VHP: toezichthouder of herstelinstantie

- **Vraag.** Registreert de applicatie maatregelen in het VHP als **herstelinstantie** of als
  **inspectiedienst**? En is elke toezichthouder van het departement ook herstelinstantie?
- **Achtergrond.** Het VHP laat een inspectiedienst alleen beveiligingsbeslissingen ingeven; een
  herstelinstantie kan elke beslissing over publieke schade ingeven (VHP-training *invoeren van
  maatregelen*, dia 49). De rollen kent het VHP per entiteit (een feit heeft `inspectiediensten` en
  `herstelinstanties`); een overdracht gaat naar een andere `herstelinstantie`. De lijst van
  instrumenten van de business wijst de beveiliging toe aan toezichthouder en herstelinstantie
  (*th & hi*), het herstel alleen aan de herstelinstantie (*hi*). DABM, art. 16.1.3 bepaalt wie
  herstelinstantie is.
- **Beslissing.**
  - **De dienst is toezichthouder en herstelinstantie.** Sommige personen hebben alleen de bevoegdheid
    van toezichthouder, anderen beide. DBS registreert in het VHP altijd als onze eigen entiteit, met
    beide rollen; er is geen keuze per gebruiker. Een overdracht gaat alleen naar een **andere**
    herstelinstantie, bv. een gemeente (UC29, *zelf overdragen*).
  - **Geen bevoegdheid per gebruiker.** DBS houdt niet bij wie herstelinstantie is, niet in de
    applicatie en niet erbuiten (gebruikersbeheer of toegangsbeheer), en dwingt niets af. Iedereen weet
    zelf voor welke beveiligings- en herstelbeslissingen hij bevoegd is: bij het kiezen van de soort
    (UC18, UC19), het opmaken en het ondertekenen (A8).
  - **Bekrachtiging** (art. 67, §2) **binnen de dienst, zonder overdracht.** Bij elke
    beveiligingsbeslissing vraagt DBS *bekrachtiging nodig?*, met *ja* als voorstel; de gebruiker
    beslist. De keuze wordt bewaard bij de beslissing, zonder verplichte reden. Bij *ja* duidt de
    beslisser in dezelfde stap de persoon aan die bekrachtigt; zonder persoon rondt hij de stap niet
    af. Die persoon krijgt een taak *bekrachtigen* (UC29) en kan ze doorgeven aan een collega. De
    bekrachtiging gaat naar het VHP als vervolgstap `BEKRACHTIGINGSBESLISSING` bij de
    beveiligingsbeslissing.
  - **Termijn.** UC24 signaleert vóór de termijn (op dag 10) aan de toegewezen persoon en de
    beslisser, met de HHM in kopie. Na dag 14 toont DBS de beslissing als *mogelijk vervallen*; de
    gebruiker registreert wat er gebeurt. DBS zet niets automatisch op vervallen: misschien was de
    bekrachtiging niet nodig, of gebeurde ze buiten DBS.
- **Afgewezen alternatieven.**
  - *Registreren als herstelinstantie of als inspectiedienst, naargelang de bevoegdheid van de
    gebruiker* (eerste voorstel): vraagt een gegeven per gebruiker dat de business niet wil bijhouden.
  - *De bevoegdheid als gegeven in het gebruikersbeheer of als rol uit het toegangsbeheer*: idem.
  - *Een overdracht binnen de eigen dienst*: het VHP kent geen overdracht aan de eigen entiteit, en ze
    is niet nodig.
  - *De taak* bekrachtigen *voor de hele groep*: de beslisser weet wie bekrachtigt en wijst zelf toe.
  - *Automatisch* vervallen *na 14 dagen*: zou afdwingen wat de gebruiker zelf beoordeelt.
  - *Altijd als herstelinstantie, met elke inspecteur herstelinstantie* (use cases, A7, 09/12/2026):
    niet elke persoon heeft die bevoegdheid.
- **Gevolg.** Use cases, *Afspraken* A7; UC01 (1a), UC17, UC18, UC24, UC29 en UC32 (7, 7a, 7b). B11
  volgt hieruit. Nog na te gaan bij het VHP: of onze dienst er als één entiteit met beide rollen
  geregistreerd is (C4).
- **Bron.** Bespreking van het schema *Maatregelendossier* en de VHP-training, 10/12/2026; lijst van
  instrumenten van de business; bespreking van 16/12/2026.
- **Status:** beslist op 16/12/2026.

### A15. Opvolging van de betaling van een dwangsom (Orafin)

- **Vraag.** Volgt de applicatie op of een verbeurde dwangsom betaald is?
- **Beslist (10/12/2026).** Binnen de scope: de titel opmaken, uitvoerbaar waarmerken en bezorgen
  aan de gerechtsdeurwaarder (Kaderdecreet, art. 70; UC26). Voor individueel geïdentificeerde
  adressanten is de uitvoerbaar gewaarmerkte beslissing zelf de titel voor de inning van verbeurde
  dwangsommen; een dwangbevel is alleen nodig voor niet individueel geïdentificeerde adressanten of
  derden (art. 70, §1, tweede lid). De invordering zelf doet de deurwaarder.
- **Voorstel.** De applicatie geeft de uitvoerbaar gewaarmerkte titel en het verschuldigde bedrag door
  aan **Orafin** (het boekhoudsysteem) en leest de betaalstatus terug, zodat UC24 een feit pas als afgehandeld ziet als
  ook de dwangsom betaald is. Tot de beslissing staat Orafin niet als systeem in de use cases
  (*Afspraken*, A6).
- **Status:** uitgesteld: de keuze volgt na de eerste release.

### A16. Releaseplan bevestigen

- **Vraag.** Wat wordt wanneer opgeleverd, en voor wie? Een eerste voorstel, om met de business af te
  stemmen; vertrekpunt was de Gliffy-storymap van het project.
- **Voorstel** ([releaseplan](releaseplan.yml), besproken in de analyse op 11/12/2026):
  - **De use case is de eenheid.** Een use case kan over releases gespreid worden als een deel van zijn
    toestanden (bv. UC27 zonder overdrachten in release 1). Geen aparte stories: het team maakt die
    later vanuit een use case en een release. De volgorde van de releases is de prioriteit, en ook de
    volgorde waarin de business de use cases valideert.
  - **Elke release is bruikbaar**: wat een release start, kan ze tot een rustpunt brengen (T12, T16,
    T26). De build controleert dat per groep.
  - **Pilot als werkafspraak.** Een release mag eerst gelden voor een pilotgroep; voorstel: de
    toezichthouders van één provincie, zoals handhaving georganiseerd is. De pilot is een
    werkafspraak, geen beperking in de applicatie. Wie nog niet aangesloten is, werkt zoals nu en
    registreert manueel in het VHP; wat iemand in DBS kan doen, doet hij niet meer manueel in het VHP.
  - **Inlezing en raadplegen** (UC31, UC96). DBS leest vanaf release 0 alle dossiers van onze entiteit
    minstens dagelijks in en blijft dat doen, ook na de uitrol, want anderen wijzigen onze dossiers in
    het VHP; bij een verschil is het VHP leidend. Vanaf release 1 kan iedereen alle dossiers raadplegen
    en filteren op provincie (afgeleid uit de locatie van de feiten) en team (A17). Een ingelezen dossier
    levert **geen taken** op: opvolgtaken komen alleen voor wat in DBS gestart werd. Wie in DBS een
    stap zet op een ingelezen dossier, krijgt taken voor die stap. Een ingelezen dossier wordt
    gekoppeld aan een stamdossier als dat eenduidig is; anders koppelt een gebruiker het. DBS eist bij
    een feit dat wij registreren minstens één locatie (UC09); het VHP eist dat niet.
  - **Voorzieningen** (V01–V25). Wat een release oplevert zonder use case te zijn, staat in een eigen
    kolom: *technisch* (in de applicatie, bv. de inlezing, de logging, Digitaal Ondertekenen van Digitaal
    Vlaanderen) of *operationeel* (errond, bv. de DPIA, opleiding). Een voorziening komt ten laatste in
    de release waarin een use case er een eerste keer om vraagt; de build controleert dat.
  - **Mobiel gebruik is nooit verplicht**: registratie achteraf op een pc kan altijd. Mobiel gebruik
    (V14) staat voorlopig onder *Later*, te bespreken met het team.
  - **Geen migratie** uit de huidige systemen: stamdossiers ontstaan bij gebruik, en wat vóór DBS
    gebeurde, staat in het VHP of in de huidige systemen (A18).
  - **Releases:**

    | Release | Wat | Voor wie |
    |---|---|---|
    | R0 | technische basis, met de inlezing uit het VHP | — |
    | R1 | controle tot in het VHP (opmaken, nalezen, ondertekenen, opladen, kennisgeven), opvolging en afsluiten; bij een monstername de verwijzing naar TOBE; zonder inspectieformulier, aanleiding en planning. Alle dossiers raadplegen, met logging | pilot; raadplegen: iedereen |
    | R2 | maatregelen en herstel, met de overdrachten | pilot |
    | R3 | aanleiding en planning | pilot |
    | R4 | inspectieformulieren, met het beheer van formulieren en sjablonen | pilot |
    | R5 | koppeling met TOBE: monstername en analyseresultaten | pilot |
    | R6 | uitrol naar alle provincies: per provincie de hele keten in één keer; de inlezing blijft lopen | iedereen |
    | Later | keuzelijsten beheren | — |

    Zo klein mogelijk, met zo veel mogelijk meerwaarde: release 1 neemt voor de pilot de dubbele
    invoer in het VHP weg (sinds 1/4/2026), release 2 laat de pilot verder bouwen op feiten die al in
    het VHP staan (bv. een herstelschikking). Het
    inspectieformulier (UC07) en aanleiding en planning (UC01–UC03) komen later: een controle kan ad
    hoc starten, en de waarnemingen staan tot dan in de vaststellingen.
  - **Eén overstap per groep.** Een nieuwe groep stapt in één keer over naar de hele keten, niet in
    stukken (voorkeur van de business, bevestigd 11/12/2026). Wie niet in de pilot zit, werkt dus tot
    de uitrol (release 6) zoals nu en registreert manueel in het VHP; raadplegen kan vanaf release 1.
  - **Rapportering groeit mee.** Elke release vanaf release 2 levert de kerncijfers (UC71) over wat de
    vorige release opleverde, voor iedereen; de aanlevering aan het datalake (V20) komt in release 2.
    Geen kerncijfers in release 1 (bevestigd 11/12/2026): ze zijn pas nuttig als er gegevens uit DBS
    zijn, en tellingen over de ingelezen dossiers die het VHP zelf bijhoudt, worden niet nagebouwd
    (UC71).
  - **Overgang.** Tot release 3 houdt de pilot aanleidingen en planning bij zoals nu. Een monstername
    gebeurt tot release 5 in TOBE zoals nu, maar de controle zit vanaf release 1 in DBS: de
    toezichthouder registreert er het monsternamenummer en koppelt het analyseverslag als stuk, zodat
    duidelijk blijft welke analyse bij welke controle hoort (UC08, UC11; afspraak 11/12/2026). Release 5
    brengt de koppeling met TOBE (V19).
  - **Nieuwe use cases**, korte versies, af te werken met de business: UC31 *Handhavingsdossiers uit het
    VHP inlezen*, UC71 *Kerncijfers raadplegen*, UC81 *Sjabloon beheren*, UC82 *Inspectieformulier
    per inspectietype beheren*, UC83 *Keuzelijsten beheren*, UC95 *Stuk opladen en beheren*, UC96
    *Handhavingsdossiers raadplegen*. UC82 volgt
    de term *inspectieformulier* uit UC07 en de userflows, niet *observatieset* van de Gliffy.
  - **Buiten de scope**: het inspectieprogramma en de planning op basis van risico (inspectiefrequentie,
    steekproef, risicoprofiel); ze liggen vóór de aanleiding (use cases, *Afspraken*, A3).
- **Te bevestigen door de business:** de volgorde, welke provincie de pilot wordt, de afspraak over
  manuele registratie, dat ingelezen dossiers geen taken opleveren, en of de overgangen aanvaardbaar
  zijn (een controle zonder inspectieformulier tot release 4).
- **Waarom.** Eén eenheid (de use case) en één nummering maken het plan leesbaar voor de business en
  het team; een plan dat de bruikbaarheid controleert, voorkomt dat een release werk start dat ze niet
  kan afmaken.
- **Bron.** [`bronnen/storymap/Storymap_Inspectie_v2.gliffy`](bronnen/storymap/Storymap_Inspectie_v2.gliffy)
  (revisie 26); afspraken in de analyse van 11/12/2026.
- **Status:** voorstel.

### A17. Inzage in dossiers en logging

- **Vraag.** Wie mag welke dossiers inkijken, en houden we bij wie dat doet?
- **Beslist door de business (16/12/2026).** Iedereen van onze entiteit ziet alle handhavingsdossiers in
  DBS, ook die van andere provincies, die waartoe een andere entiteit ons toegang gaf (C5), en die
  buiten DBS geregistreerd werden (UC31, UC96).
- **Voorstel aan de functionaris voor gegevensbescherming** (de business volgt het, 16/12/2026):
  - **Wat DBS logt:** het openen van een dossier en het openen of downloaden van een stuk, waar dat ook
    gebeurt in DBS: wie, wat, wanneer. Geen zoekopdrachten of lijsten met resultaten: die leveren veel
    gegevens op en zeggen weinig over wie wat las. Wijzigingen (wie zette welke stap) worden sowieso
    bijgehouden.
  - **Wie de log inkijkt:** functioneel beheer, en de functionaris voor gegevensbescherming op vraag;
    niet de HHM. De log is een controle-instrument, geen instrument om het werk op te volgen.
  - **Bewaartermijn van de log**, getoetst op 16/12/2026:
    - De AVG legt geen termijn vast: niet langer dan nodig voor het doel (art. 5, lid 1, e), te
      verantwoorden (art. 5, lid 2) en vermeld in het verwerkingsregister (art. 30). De log bevat zelf
      persoonsgegevens. Zijn doel is na te gaan wie een dossier inkeek, bij een klacht, een vraag van
      een betrokkene of een onderzoek naar misbruik.
    - Het Kaderdecreet, art. 6, §1, legt de maximale bewaartermijnen voor persoonsgegevens die op
      grond van het decreet verwerkt worden vast in de **beheersregels** (Bestuursdecreet, art. III.81,
      §2), vastgesteld door de Vlaamse Regering, met als criteria onder meer of de feiten nog een
      sanctie, herstel of beroep kunnen gronden.
    - Praktijk: de KSZ-wet (art. 3ter, 5°) vraagt minstens tien jaar voor de logs van het KSZ-netwerk;
      MAGDA bewaart zijn auditlog tien jaar, waarvan zes maanden online. Dat geldt niet rechtstreeks
      voor DBS.
    - **Voorstel (a): de log volgt het dossier.** Een raadpleging wordt bewaard zolang het
      geraadpleegde dossier bewaard wordt, en verdwijnt met het dossier, volgens de beheersregels
      (V24). **Alternatief (b):** een vaste termijn van tien jaar, zoals bij KSZ en MAGDA; dan kan de
      log langer bestaan dan het dossier, of net te vroeg verdwijnen.
    - Niet nagegaan: de bestaande beheersregels van de entiteit, en of daar al een termijn voor logs
      in staat.
  - De log is er vanaf release 1, samen met het raadplegen (V10); de DPIA en het verwerkingsregister
    zijn V16.
- **Waarom.** Handhaving is per provincie georganiseerd, maar dossiers lopen over provincies en teams
  heen; wie een dossier opvolgt of een controle voorbereidt (UC03), moet ook dossiers van anderen kunnen
  lezen. Pv's en verslagen van vaststelling bevatten gegevens over strafbare feiten (AVG, art. 10):
  een ruime inzage binnen de entiteit is te verdedigen als ze gelogd en controleerbaar is.
- **Afgewezen alternatieven.** *Inzage per provincie of team, de rest op aanvraag*: dossiers lopen over
  provincies heen. *Een markering* vertrouwelijk: alleen zinvol als de business zulke gevallen kent.
  *Zoekopdrachten loggen*. *De HHM als lezer van de log*.
- **Te bevestigen door:** de functionaris voor gegevensbescherming: de grondslag, wat gelogd wordt, wie
  de log inkijkt en de bewaartermijn (a of b).
- **Bron.** Afspraak in de analyse van 11/12/2026; UC96; bespreking van 16/12/2026; AVG, art. 5, 10 en
  30; Kaderdecreet, art. 6; [MAGDA, *Logging diensten*](https://vlaamseoverheid.atlassian.net/wiki/spaces/MG/pages/494437287/Logging+diensten);
  [KSZ, *Beleidslijn logbeheer*](https://bcss.fgov.be/sites/default/files/assets/gegevensbescherming/bld_log_logbeheer.pdf).
- **Status:** deels beslist: de inzage is beslist op 16/12/2026; de logging is een voorstel aan de
  functionaris voor gegevensbescherming.

### A18. Migratie bij de uitfasering

- **Vraag.** Migreren we gegevens uit de huidige systemen naar DBS, en zo ja, wanneer?
- **Beslissing** (16/12/2026; afspraak in de analyse van 11/12/2026):
  - **Niets migreren bij de start.** Stamdossiers ontstaan bij gebruik (UC01, UC05), aangevuld
    uit de KBO en de basisregisters (V15); eerst zoeken op ondernemingsnummer en capakey voorkomt
    dubbele stamdossiers. Ingelezen dossiers uit het VHP worden gekoppeld zodra er een passend
    stamdossier is (UC31).
  - **Een migratie is optioneel en komt, als ze er komt, helemaal op het einde van het project**
    (V27, in het releaseplan onder *Later*).
  - **Historiek.** Wat vóór DBS gebeurde, staat in het VHP (registratie verplicht sinds 1/4/2026;
    raadpleegbaar in UC96) en, voor het oudere werk, in de huidige systemen, die raadpleegbaar blijven.
    UC02 en UC03 tonen geen actiepunten of controles van vóór DBS. Een verwijzing naar het dossier in het
    huidige systeem bij een stamdossier is een mogelijke uitbreiding, als de pilot ze mist.
- **Uitgesteld tot de uitfasering** van de huidige systemen (V21): welke gegevens (stamdossiers,
  controles, actiepunten, verslagen) gemigreerd of gearchiveerd worden, tot wanneer de oude gegevens
  raadpleegbaar blijven, en de bewaartermijnen (V24; Kaderdecreet, art. 6). De keuze hangt af van wat
  de pilot in DBS opbouwt en van de beheersregels. Wat met de *lopende* dossiers van een groep gebeurt
  bij de overschakeling, is een eigen vraag.
- **Waarom.** Een migratie uit twee oude systemen is veel werk en vraagt keuzes die nog niet
  gemaakt zijn (waaraan een stamdossier hangt, A4). Zonder migratie kan release 1 starten, en de
  keuze valt pas wanneer ze echt nodig is.
- **Afgewezen alternatieven.** *Stamdossiers overnemen vóór release 1*: vraagt eerst A4. *Een beperkte
  migratie van de historiek vóór de uitrol*: veel werk voor wat in het VHP en de huidige systemen
  raadpleegbaar blijft.
- **Bron.** Afspraak in de analyse van 11/12/2026; Gliffy (*migratie uit de huidige systemen*);
  bespreking van 16/12/2026.
- **Status:** beslist op 16/12/2026, behalve wat gemigreerd of gearchiveerd wordt: uitgesteld tot de
  uitfasering (V21).

### A19. Van themaspecifiek gegeven naar vastgesteld feit

- **Vraag.** Hoe volgen UC07 (inspectietype afhandelen) en UC09 (vaststelling registreren) op elkaar:
  wat is een themaspecifiek gegeven, hoe hangt het aan een vaststelling en een vastgesteld feit, en
  hoe komt de toezichthouder met zo weinig mogelijk tussenstappen van een gegeven tot een feit in het
  VHP?
- **Beslissing.**
  - **Drie lagen.**

    | Laag | Inhoud | Leeft |
    |---|---|---|
    | **waarneming** (UC07) | wat de toezichthouder ziet, telt of meet over een object | één controle |
    | **vaststelling** (UC09) | tijdstip, toezichthouder, controle, omschrijving, 0..n waarnemingen, belanghebbenden met hoedanigheid, stukken, locatie, oordeel; bij een dreigende schending optioneel een rechtsbrononderdeel | één controle |
    | **vastgesteld feit** | soort, rechtsbrononderdeel, vermoedelijke overtreder(s) en andere belanghebbenden met VHP-rol, handhavingsdossier | zolang het feit duurt (A2) |

  - **Themaspecifieke gegevens zijn waarnemingen.** De naam of identificatie hoort bij het object
    (*buis X*, *stal A*); elke waarde die de toezichthouder vaststelt (diameter, materiaal, aantal
    zoogkoeien) is een waarneming op het moment van de controle, ook als ze zelden verandert.
    Themagegevens en metingen zijn één soort waarneming met een andere procedure (tellen of kijken,
    of een meettoestel).
  - **Objecten zijn blijvend.** Een object hoort bij het stamdossier en wordt bij een volgende controle
    teruggevonden. Het inspectieformulier (UC82) bepaalt per inspectietype welke objectsoort uit welke
    bron komt; standaard beheert de inspectie de objecten zelf, behalve wat een bronsysteem heeft.
    **Emissiepunten komen alleen uit RIEPR of TOBE**: de applicatie maakt ze niet aan. Ontbreekt een
    emissiepunt, dan maakt de gebruiker het aan in TOBE (de applicatie toont een link). De
    vaststelling kan intussen zonder emissiepunt, met locatie, foto en omschrijving; het systeem maakt
    een taak (UC92) die sluit zodra het punt gekoppeld is, en waarschuwt (zonder te blokkeren) bij het
    afsluiten van de controle (UC12) en bij het opmaken van het pv (UC16). Het VHP vraagt geen
    emissiepunt (`PostLocatieDto`).
  - **Vijf oordelen, op de vaststelling.** *Controle geen schending*, *dreigende schending*,
    *inbreuk*, *misdrijf*, *normschending*. Alleen de laatste drie maken een vastgesteld feit en gaan
    naar het VHP, met het oordeel als `vastgesteldFeit.soort`. *Controle geen schending* is de waarde
    `CONTROLE_GEEN_SCHENDING` van het VHP, maar wordt niet doorgegeven; *dreigende schending* bestaat
    alleen in de applicatie (A1). *Nog te bepalen* is geen zesde waarde maar een leeg oordeel, verplicht
    in te vullen om de controle af te sluiten. *Controle geen schending* wordt alleen expliciet
    geregistreerd: een gegeven zonder vaststelling betekent *geen oordeel*, niet *in orde*.
  - **Waarnemingen hangen aan de vaststelling**, veel-op-veel, nooit rechtstreeks aan een feit. Een
    vaststelling steunt op nul of meer waarnemingen (nul bv. bij *exploiteert zonder vergunning*, of
    zonder inspectieformulier). Inspectietype, object en locatie volgen uit de waarnemingen.
  - **Belanghebbenden op twee plaatsen.**
    - Een **vaststelling** mag een of meer belanghebbenden hebben, optioneel bij elk oordeel, elk met
      nul of meer **hoedanigheden** en zonder VHP-rol: die bestaat alleen op het feit. Standaard: de
      belanghebbenden en hoedanigheden van de gekoppelde waarnemingen (UC07), anders die van de
      controle. Ze gaan niet naar het VHP.
    - Een **feit** heeft een eigen lijst, elk met precies één VHP-rol. Bij een nieuw feit vult het
      systeem ze voor met die van de vaststelling, met de rol *vermoedelijke overtreder*. Bij een
      bestaand feit blijft de lijst van het feit; wijkt een vaststelling af, dan signaleert het systeem
      dat alleen, en de toezichthouder lost het op met de regels van A2.
    - Na de keuze van een belanghebbende tonen UC15 (waarschuwing) en UC16 (pv) de **feiten** waarin
      hij vermoedelijke overtreder is, en UC14 (raadgeving) de **vaststellingen** met dreigende
      schending waarop hij staat. Het feit is de scheidingslijn voor het pv.
    - Of een dreigende schending een belanghebbende moet hebben om de controle af te sluiten: B23
      (uitgesteld).
  - **Twee startpunten, één UC09.** *Vanuit een gegeven* (een knop naast het gegeven in het formulier):
    de waarnemingen zijn gekoppeld, en object, locatie, belanghebbende, inspectietype, stukken en het
    voorgestelde rechtsbrononderdeel zijn voorgevuld. *Los vanuit de controle*: de vaststelling start
    leeg, en de toezichthouder duidt zelf de waarnemingen aan.
  - **Rechtsbrononderdeel als suggestie.** Het inspectieformulier geeft per gegeven een
    rechtsbrononderdeel mee als suggestie, die de toezichthouder kan aanpassen of aanvullen.
  - **Nieuw of bestaand feit.** Bij inbreuk, misdrijf of normschending stelt het systeem een open
    feit voor in het stamdossier met hetzelfde object, en met hetzelfde rechtsbrononderdeel zodra dat
    bekend is; de toezichthouder
    bevestigt, of kiest een nieuw feit met een reden uit A2. Zonder kandidaat maakt het systeem meteen
    een nieuw feit. Het stelt ook een eerdere vaststelling met *dreigende schending* voor (zelfde
    object en rechtsbrononderdeel): het nieuwe feit verwijst ernaar, zodat de voorgeschiedenis
    zichtbaar blijft. Een dreigende schending is geen feit-in-wording.
  - **Vergrendeling.** Een feit ligt vast vanaf het opmaken van het pv of verslag van vaststelling; een
    ander oordeel later wijzigt de soort niet en gaat als aanvullende inlichting in een navolgend stuk
    (A2).
  - **Signaal bij een norm** (*nice to have*): waar een norm gestructureerd beschikbaar is, toont het
    systeem naast het gegeven dat het de norm overschrijdt, met één klik naar een voorgevulde
    vaststelling zonder oordeel. Nooit een automatische vaststelling: het oordeel is van de
    toezichthouder (Kaderdecreet, art. 9).
- **Waarom.** De drie lagen hebben elk iets wat de andere niet hebben: een waarneming is bewijs met een
  tijdstip, een vaststelling het oordeel van één toezichthouder op één moment, een feit het juridische
  object dat over controles heen loopt en naar het VHP gaat (A2, D3). De kwalificatie, het
  rechtsbrononderdeel en de overtreders staan op het feit, zoals in het VHP. De voorvulling vanuit het
  gegeven en het voorstel van een bestaand feit maken van het gewone geval drie stappen: gegeven
  kiezen, oordeel kiezen, bevestigen.
- **Afgewezen alternatieven.**
  - *Themagegevens als vaste beschrijving van het object*: dan is het verschil tussen twee controles
    niet te zien.
  - *Objecten alleen binnen de controle*: dan is er geen opvolging en geen voorvulling uit de
    voorbereiding.
  - *Vaststelling aan het inspectietype of aan het object in plaats van aan de waarnemingen*: minder
    precies, en een dubbele koppeling.
  - *Alles op de vaststelling, ook kwalificatie en rechtsbron*: dan moet een feit dat blijft duren
    kiezen tussen vaststellingen.
  - *Een grof oordeel plus een aparte kwalificatie*: twee keuzes waar één volstaat.
  - *Een voorlopig emissiepunt in de applicatie*: emissiepunten komen alleen uit RIEPR of TOBE.
  - *Een blokkering bij een ontbrekend emissiepunt*: het VHP vraagt geen emissiepunt.
  - *Een ander oordeel later als wijziging in het VHP of als nieuw feit*: botst met de vergrendeling en
    met de drie redenen voor een nieuw feit (A2).
  - *Een dreigende schending als feit-in-wording*: een extra objectsoort, en een feit is wat naar het
    VHP kan.
  - *Belanghebbenden alleen op het feit*: dan heeft een vaststelling zonder feit (controle geen
    schending, dreigende schending) niemand, en heeft een raadgeving geen basis.
  - *Een VHP-rol op de vaststelling*: een rol als vermoedelijke overtreder bij controle geen schending
    klopt niet, en de rol gaat alleen met een feit naar het VHP.
  - *De belanghebbenden van het feit afleiden uit zijn vaststellingen*: dan verandert de lijst na het
    vastleggen met elke nieuwe vaststelling.
  - *Een afwijkende belanghebbende automatisch toevoegen of een nieuw feit voorstellen*: de
    toezichthouder beslist zelf, het systeem signaleert alleen.
- **Gevolg.** UC07, UC09, UC10, UC12, UC14, UC15, UC16 en UC82 aangepast; A2 verstrengd; de thesaurus
  (*vaststelling*, *vastgesteld feit*). Wie de formulieren met objectsoorten en rechtsbronsuggesties
  beheert: B7.
- **Bron.** Bevraging van 15/12/2026 over de aansluiting van UC07 en UC09, met de voorbeelden
  gasveiligheid (buis: naam, diameter, materiaal) en een stal (aantallen zoogkoeien, kalveren,
  vaarzen).
- **Status:** beslist op 15/12/2026.

---

## 3. Deel B: praktische vragen uit de use cases (business)

| Punt | Use case | Vraag | Voorstel | Status |
|---|---|---|---|---|
| B1 | UC01 | Welke soorten aanleiding zijn er, en komen klachten ook binnen via een extern meldpunt dat we moeten koppelen? | Soorten: volgens planning, klacht, melding, incident, handhavingsverzoek (A6, beslist 15/12/2026). Meldpunt: open. | voorstel / open |
| B2 | UC02 | Moet de applicatie een agenda of de beschikbaarheid van toezichthouders tonen? | Nee: de geplande dag volstaat. | voorstel |
| B3 | UC03 | Wordt meetapparatuur in DBS of in TOBE gereserveerd? | — | open |
| B4 | UC04, UC08 | Wordt het monsternameverslag in DBS of in TOBE gemaakt en ondertekend, en hoe? | In DBS, op het toestel, omdat een aanwezige op de exploitatie op het terrein kan meetekenen. Het monsternameverslag is geen bestuursdocument van het VHP, dus art. 4 (gekwalificeerde handtekening) geldt er niet voor; een eenvoudige elektronische handtekening volstaat. | voorstel |
| B5 | UC04 | Na hoeveel dagen volgt de applicatie een ontbrekend analyseverslag op, en hangt dat af van het inspectietype? | Een instelbare termijn per inspectietype; de waarde geeft de business. | voorstel / open |
| B6 | UC06 | Hoe komen zelfcontroledata binnen (upload, koppeling met een ander systeem)? | — | open |
| B7 | UC07, UC81–UC83 | Wie beheert de inspectieformulieren en de codes van het Omgevingshandhavingsplan (OHP), de sjablonen en de keuzelijsten? | — | open |
| B8 | UC11 | Gebeurt de toetsing aan de norm in TOBE of in DBS? | In RIGHA en TOBE, niet in DBS. DBS neemt de resultaten en de toetsing over als alleen-lezen gegevens; de toezichthouder maakt de vaststelling (D16). | voorstel (23/12/2026) |
| B9 | UC15 | Hoe is het waarschuwingsnummer opgebouwd ("waarschuwings-nr. na datum (controle)")? | — | open |
| B10 | UC16 | Genereert de applicatie het pv-nummer zelf volgens de opbouw van het parket, of vraagt ze het aan? | — | open |
| B11 | UC18 | Welke beslissingen over publieke schade neemt de inspectie zelf, en welke (dagvaarding, publieke herstelvordering) gaan via een andere dienst? | Volgt uit A14: een herstelinstantie kan ze allemaal ingeven, ook de herstelvordering, de dagvaarding en een ontvangen gerechtelijke beslissing (UC30). Onze dienst is herstelinstantie; DBS beperkt de soorten niet, de gebruiker kent zijn bevoegdheid. | beslist (16/12/2026) |
| B12 | UC24 | Hoeveel dagen vooraf verschijnt een naderende termijn in de werkvoorraad? | Instelbaar; de standaardwaarde geeft de business. | voorstel / open |
| B13 | UC25 | Langs welk kanaal komen meldingen van uitvoering binnen (mail, e-loket)? | — | open |
| B14 | UC94 | Welke indicatoren wil de HHM op teamniveau zien (aantal open dossiers, gemiddelde doorlooptijd, …)? | — | open |
| B15 | UC24 | Wat is een *herinnering* (instrument 28 in de lijst van de business, zonder wettelijke grondslag, voor toezichthouder en herstelinstantie)? Waaraan herinnert ze, doet ze een termijn lopen, en gaat ze als stuk naar het VHP? | Vermoeden: een brief na het verstrijken van de termijn van een waarschuwing of aanmaning, zonder nieuwe termijn met rechtsgevolg; een bestuursdocument zonder soort in het VHP, dat intern blijft. | open |
| B16 | UC09 | Hoe registreert de applicatie het in bewaring nemen of in zekerheid brengen van dieren, voorwerpen, dragers of documenten als bewijs, met of zonder verzegeling (Kaderdecreet, art. 17)? | Een stap bij de vaststelling (UC09, 8a): de **akte van bewaring** als stuk, met wat in bewaring genomen is, bij wie, waar het bewaard wordt, of het verzegeld is, en of de houder kennis nam en akkoord ging (art. 17, §2); het afschrift voor de houder volgt uit dat stuk. De teruggave (art. 17, §3) wordt een taak (UC92). | voorstel |
| B17 | UC20, UC24 | Wat is een **werkdag** voor de termijnen in werkdagen (Kaderdecreet, art. 7: de derde werkdag na de afgifte; art. 67: vijf en twee werkdagen)? Het Kaderdecreet definieert het woord niet. | Een kalender van werkdagen met de wettelijke feestdagen (releaseplan, V25), gelezen zo dat een termijn nooit te vroeg begint en we een eigen termijn nooit missen: voor de **aanvang van een termijn voor een ander** telt de zaterdag niet als werkdag; voor een **uiterste datum voor onszelf** (bevestiging binnen vijf werkdagen, afschrift van de bekrachtiging binnen twee) telt hij wel mee. Te bevestigen door een jurist. | voorstel |
| B18 | UC02 | Plant een toezichthouder ook een controle op eigen initiatief, zonder aanleiding of opvolgtaak? | Ja: de taak is optioneel (nul of één per controle). Zonder taak kiest de toezichthouder het stamdossier en de inspectietypes zelf (UC02, 1a). Een ad-hoccontrole op het terrein heeft al geen taak (UC05). | voorstel |
| B19 | UC05, UC10 | Hoe verhoudt het terreinbezoek zich tot de controle? Voorbereiding, terreinbezoek en verwerking op kantoor zijn één controle (afspraak 11/12/2026), maar UC05 legt een starttijd vast bij aankomst en UC10 een eindtijd bij vertrek. Kan één controle meerdere terreinbezoeken hebben (bv. een inspectie over twee dagen)? | Het terreinbezoek is een deel van de terreincontrole, met een eigen begin (UC05, of een volgend bezoek bij een open controle) en einde (UC10). Een terreincontrole heeft één of meer terreinbezoeken; de controle zelf begint bij het starten (UC05) en eindigt bij het afsluiten (UC12). Een administratieve controle heeft geen terreinbezoek. | beslist (11/12/2026) |
| B20 | UC05, UC06 | Is *nakijken zelfcontrole* een derde soort controle (zoals in `vhp-afstemming.md` §3), of een manier van werken binnen een controle? | Een manier van werken: de soorten zijn *terreincontrole* en *administratieve controle*. Zelfcontroledata nakijken kan in beide (UC06); gebeurt het volledig op kantoor, dan is het een administratieve controle. De thesaurus houdt *zelfcontrole* als begrip, niet als soort controle. | beslist (11/12/2026) |
| B21 | UC02, UC05 | De soort ligt vast bij het plannen. Wat als een geplande administratieve controle toch een terreinbezoek krijgt, of een geplande terreincontrole volledig op kantoor afgehandeld wordt? | De soort volgt de regel van B19: een controle met minstens één terreinbezoek is een terreincontrole, een zonder is een administratieve controle. Zolang er geen terreinbezoek is, past de toezichthouder de soort aan bij het starten (UC05, stap 2). Start hij een terreinbezoek bij een open administratieve controle, dan wordt ze een terreincontrole (zoals UC05, 1c); de vaststellingen en stukken blijven eraan hangen. Een controle met een terreinbezoek kan niet meer administratief worden. Afgewezen: de controle afsluiten en een nieuwe starten, omdat voorbereiding en verwerking bij één controle horen (B19). | voorstel |
| B22 | UC02, UC05, UC10 | Hoe heet en wat is de groepering van transporten bij ketentoezicht? Afgesproken (15/12/2026): elk transport is een eigen terreincontrole met de vervoerder als stamdossier; een geplande actie groepeert ze. | **Ketentoezichtactie** (naam beslist op 16/12/2026: de business neemt de werknaam over; begrip in de thesaurus, definitie afgeleid): geen controle, zonder eigen vaststellingen of verslag; ze draagt dag, locatie, toezichthouders en inspectietypes, die elke transportcontrole overneemt (*volgend transport*, één klik). Alleen voor ketentoezicht, geen algemeen begrip voor andere groepen van controles (16/12/2026). Geen term in het VHP of de regelgeving; de *gezamenlijke controles* van het Seveso-samenwerkingsakkoord (art. 33, §3) zijn controles door meerdere inspectiediensten samen, iets anders. Afgewezen: één controle voor de hele actie (zwaar opsplitsen van belanghebbenden en pv's), losse controles zonder groepering (geen planning, geen rapportering per actie) en een breder begrip. | beslist (15/12/2026: de groepering; 16/12/2026: de naam) |
| B23 | UC09, UC12, UC14 | Moet een vaststelling met *dreigende schending* een belanghebbende hebben om de controle af te sluiten, omdat een raadgeving een geadresseerde nodig heeft? | Nee: de raadgeving is optioneel en UC14 kiest de geadresseerden zelf (A19). | uitgesteld (15/12/2026) |

De vragen bij UC13 (wie beslist over het opladen van een controleverslag), UC14 (raadgeving en
dossier) en UC28 (een automatisch gesloten dossier terugdraaien) zijn opgenomen in A7, A1 en A3.

---

## 4. Deel C: vragen aan het VHP

Nagekeken op 10/12/2026 in de API-specificatie (release R115, `analyse/bronnen/vhp/`) en op
[Confluence](https://vo-ajh.atlassian.net/wiki/spaces/VH/overview?homepageId=12550999). Vijf vragen
zijn daarmee beantwoord; C4 en C7 blijven open, maar kleiner. C8, C9 en C10 kwamen later en zijn nog niet nagekeken. C11 kwam
op 14/12/2026, na het nakijken van Confluence; C12 op 16/12/2026 (A13). De voorstellen die volgden uit C1, C5
en C6 zijn beslist op 10/12/2026 en verwerkt (deel E).

| Punt | Vraag | Antwoord uit de documentatie | Status |
|---|---|---|---|
| C1 | Mag `vastgesteldFeitIds` van een maatregelendossier feiten uit meerdere handhavingsdossiers, of van een andere entiteit, bevatten? | Ja, technisch wel. Bij *post Maatregelendossier* controleert het VHP alleen dat elk feit bestaat en dat onze entiteit toegang heeft tot alle feiten. Het hoeven geen feiten uit hetzelfde handhavingsdossier te zijn. Een feit van een andere entiteit kan erin als we er toegang toe hebben (zie C5). Verder moeten de belanghebbenden in de beslissingen ook op die feiten staan (*Proces – Toevoegen maatregelendossier*). De FAQ over maatregelen raadt bij één feit met meerdere pv's en overtreders één handhavingsdossier en één maatregelendossier aan. **Gevolg:** onze beperking tot feiten uit hetzelfde dossier (E, 08/12/2026) is een eigen keuze, geen regel van het VHP. Beslist op 10/12/2026: we houden die beperking. **Herzien op 10/12/2026:** we volgen het VHP; een maatregelendossier heeft één publieke schade, met feiten uit een of meer handhavingsdossiers, ook van een andere entiteit waartoe we toegang hebben (VHP-training *invoeren van maatregelen*, dia's 19–20; UC17). | beantwoord, beslist |
| C2 | Welk basisregister hoort bij `perceel.objectId` in `PostLocatieDto`? | Bij een perceel is `objectId` de **capakey**, in de vorm `00000A0000-00A000` of `00000A0000/00A000`. Het VHP controleert dat het perceel bestaat en niet gehistoreerd is (via de Capakey-dienst en het Gebouwen- en Adressenregister). Adres, gebouw en gebouweenheid gebruiken de object-id's van het **Gebouwen- en Adressenregister**. Een locatie in Brussel kan alleen als niet-gespecificeerde locatie (*post VastgesteldFeitLocaties*; Release 27; *Geïntegreerde Vlaamse Bouwstenen*). | beantwoord |
| C3 | In welk coördinatenstelsel staan de coördinaten van een `PointDto`? | **Lambert 72** (EPSG:31370). Bij `center` moeten x en y tussen 20000 en 300000 liggen, met een punt of een komma voor de decimalen. Een `boundingBox` heeft minstens vier punten, en het eerste punt is gelijk aan het laatste (*post VastgesteldFeitLocaties*). De GET-dto's geven ook `boundingBoxWkt` terug als `SRID=31370;POLYGON(…)`. **Gevolg:** in de data een `geo:wktLiteral` met de CRS-IRI van EPSG:31370 (R11). | beantwoord |
| C4 | Hoe wordt een beveiligingsmaatregel zonder vastgesteld feit (DABM, art. 16.1.4) geregistreerd? Is *controle geen schending* bedoeld als drager van zo'n beslissing? | Gedeeltelijk beantwoord. Een *bestuurlijke beveiligingsbeslissing* is een beslissing over publieke schade, en een inspectiedienst mag ze toevoegen (*post PubliekeSchadeBeslissingen v2*). Daarvoor is een publieke schade nodig in een maatregelendossier, en dat dossier ontstaat "steeds op basis van reeds vastgestelde feiten" (*Proces – Toevoegen maatregelendossier*). Een beveiliging zonder plaats kan wel, met *rechtstreekse impact op onroerende goederen* = nee; de FAQ over maatregelen geeft een stakingsbevel aan een persoon als voorbeeld. Over *Controle – geen schending* zegt het VHP alleen dat zo'n feit nooit in een handhavingsbeslissing komt (Release 21), niet dat het een beveiliging kan dragen. **Rest van de vraag:** mag een maatregelendossier steunen op een feit van het type *Controle – geen schending*? `vastgesteldFeitIds` is verplicht, maar de specificatie geeft geen minimum. Tot het antwoord valt een beveiligingsmaatregel zonder schending buiten scope (A12, ingetrokken op 16/12/2026). **Ook na te gaan:** is onze dienst in het VHP één entiteit met de rollen inspectiedienst en herstelinstantie (A14)? | open |
| C5 | Mogen wij een stuk koppelen aan een feit dat een andere entiteit (bv. de politie) aanmaakte? Geven de zoekfuncties ook dossiers van andere entiteiten terug? | Alleen als we toegang hebben. In de aansluitertoepassing ziet een entiteit de dossiers die ze zelf aanmaakte, en de dossiers waaraan ze werd toegevoegd als beboetings- of herstelinstantie of als `dossierverantwoordelijke` (*Structuur van het VHP*). Een stuk koppelen aan een feit vraagt toegang tot het feit en tot het stuk (*post VastgesteldFeitStuk*). Toegang tot een stuk krijgen we via het eigen dossier of via een kennisgeving (*get Stukken v3*). Dossiers van andere entiteiten raadpleeg je in de handhavingsbibliotheek: een venster in de gebruikersinterface, per besluit van de Vlaamse Regering en op basis van *need to know*. Afgeleid: de zoekfuncties van de aansluiter-API (`…/zoeken`) geven alleen dossiers terug waartoe we toegang hebben. Confluence zegt dat niet letterlijk. **Gevolg:** de stap *bestaand dossier zoeken* (A2, UC22 stap 1) vindt een dossier van de politie alleen als de politie ons eraan toevoegde. Beslist op 10/12/2026: die stap zoekt in onze eigen dossiers. Wordt een dossier van een andere entiteit buiten de applicatie gevonden, dan vraagt de toezichthouder toegang aan of maakt hij een eigen dossier (A2). | beantwoord, beslist |
| C6 | Is `referentieVlaamseCodexArtikel` het artikel-id van de Codex? | Ja. `artikelId` en `documentId` moeten bestaan in de Vlaamse Codex: het VHP controleert ze sinds v2 bij de Codex-API (`codex.opendata.api.vlaanderen.be/api/WetgevingArtikel/<id>`). Het VHP verwacht een artikel met de strafbepaling én het inhoudelijke artikel, waarvan minstens één uit een basisdecreet (DABM = 1002838, VCRO = 1018245). Lokale regelgeving: verwijs naar het artikel van het decreet dat erover gaat, en zet de lokale bepaling als tekst in `omschrijving` (*post VastgesteldFeitRechtsbrononderdeel V2*; *FAQ – gebruik van het VHP*). **Gevolg voor D5:** voor een bijzondere vergunningsvoorwaarde of een RUP-voorschrift volgen we dezelfde werkwijze. Beslist op 10/12/2026: we verwijzen naar het artikel van het decreet dat de voorwaarde of het voorschrift afdwingbaar maakt, en de voorwaarde komt als tekst in `omschrijving` (D5). | beantwoord, beslist |
| C7 | Hoe registreren we een beslissing op een onontvankelijk handhavingsverzoek als er geen vastgesteld feit is? | Gedeeltelijk beantwoord. *Beslissing op handhavingsverzoek* is een beslissing over publieke schade. Daarvoor gelden deze voorwaarden: het stuk heeft het type *Beslissing op handhavingsverzoek*, er is minstens één adressant (als vermoedelijke overtreder of andere belanghebbende gekoppeld aan de publieke schade), elke publieke schade heeft een stuk van het type *Handhavingsverzoek* en minstens één rechtsbrononderdeel, en alleen een entiteit met het recht *Herstelinstantie* mag de beslissing toevoegen (*post PubliekeSchadeBeslissingen v2*; *Mogelijke stuktypes per concept*). Een beslissing zonder vastgesteld feit en zonder publieke schade is niet beschreven. **Rest van de vraag:** hoe registreren we een onontvankelijk verzoek als er geen feit is? En registreert de toezichthouder de beslissing, of de herstelinstantie (de FAQ meldt dat het departement die twee bevoegdheden opsplitst)? Zie A6. **Aanvulling 15/12/2026** (e-learning *Handhavingsverzoeken*): de inspectiedienst mag het verzoek ingeven, alleen de herstelinstantie de beslissing; een niet-inwilliging zonder verdere maatregelen is een van de mogelijkheden, maar ook dan via een maatregelendossier met publieke schade, en `PostMaatregelendossierDto` vraagt `vastgesteldFeitIds`. Blijft open: aanvaardt het VHP een maatregelendossier zonder vastgesteld feit, voor een verzoek dat onontvankelijk is zonder controle (UC32, 3b en 5a)? | open |
| C8 | Hoe registreren en bezorgen we een uitvoerbaar gewaarmerkt **dwangbevel** (Kaderdecreet, art. 70, §1, tweede lid: voor bedragen van niet individueel geïdentificeerde adressanten of derden)? Het VHP heeft stuktypes voor een *uitvoerbaar gewaarmerkte beslissing*, maar niet voor een dwangbevel, en een dwangbevel is geen beslissing over publieke schade. | Niet nagekeken op Confluence. **Voorstel:** vragen of een dwangbevel als stuk bij de beslissing met de dwangsom kan, zodat de kennisgeving aan de gerechtsdeurwaarder via het VHP loopt (UC23, UC26); anders bezorgt de applicatie het buiten het VHP. | open |
| C9 | Hoe vaak mogen we alle handhavingsdossiers van onze entiteit opvragen (`…/handhavingsdossiers/zoeken`, daarna per dossier; volume en paginering), en is er een manier om alleen gewijzigde dossiers op te halen? De zoekfilters kennen een datum van het feit, geen datum van wijziging. | — (nodig voor UC31, minstens dagelijks) | open |
| C10 | ~~Vindt de zoekfunctie met `locatieFilter.gemeenteNiscode` ook de dossiers waarvan een feit een locatie heeft als gebouw, adres of perceel?~~ | Niet meer nodig: DBS leest alle dossiers in en leidt de provincie zelf af; het VHP geeft bij elke locatie een `gemeenteNiscode` terug (alle `GetLocatie…Dto`). Een feit mag in het VHP zonder locatie (*post VastgesteldFeit*, *post VastgesteldFeitLocaties*, Confluence, 11/12/2026). | ingetrokken |
| C11 | Welke datum geldt als datum van kennisgeving voor een stuk dat via de **eBox** bezorgd wordt, aangetekend of niet? Het Kaderdecreet (art. 7) regelt alleen de aangetekende brief. | Nagekeken op Confluence (14/12/2026). Een kennisgeving via het VHP is een beveiligde zending, via eBox of aangetekend (FAQ *kennisgeving*); een eBox-bericht komt binnen het uur aan. `GetKennisgevingDto` geeft voor de eBox alleen *gelezen* (ja of nee, zonder tijdstip) en `tijdstipKennisgevingVerstuurd`; voor papier `tijdstipAfgeleverd` en de bpost-status met haar geschiedenis; `datumOntvangstbevestiging` vult de aansluiter zelf in (*get KennisgevingById*, *put Kennisgeving*). Welke datum voor de eBox juridisch geldt, zegt de documentatie niet. **Voorstel in afwachting:** de derde werkdag na de verzending, zoals bij een aangetekende brief (UC24). | open |
| C12 | Mag een inspectiedienst of herstelinstantie een stuk van het type *beslissingsfiche parket* (`BESLISSINGSFICHE_PARKET`) bij een vastgesteld feit zetten, als de beslissing van het parket per mail of post binnenkomt? En wanneer zet het parket zijn beslissingen zelf in het VHP? | Niet nagekeken. De API kent het type en de notificatie `STUK_TOEGEVOEGD_AAN_VASTGESTELD_FEIT`, maar zegt niet wie het type mag gebruiken. Tot het antwoord bewaart DBS een manueel geregistreerde beslissing intern (A13). | open |

---

## 5. Deel D: thesaurus en model (analyse)

Deze punten beslissen we zelf; ze staan hier zodat ze niet verloren gaan. D1–D10 zijn beslist en
in de thesaurus verwerkt (08/12 en 10/12/2026); D11 en D12 zijn voorstellen die de business nog bevestigt
(in D11 staat ook nog een keuze over *stedenbouwkundige handeling* open),
omdat ze begrippen schrappen of verruimen, net als D14, D15 en D16, die begrippen aanscherpen; van D13 is de afbakening beslist (23/12/2026). Nog te doen bij de datavoorbeelden: de tabel van ELI
naar Codex-artikel (D5), en in fase 2 de keuze tussen klasse en codelijst (D1, D9; R18).

- **D1. Beslissing en document.** Beslist op 08/12/2026: vier lagen — **feit** (vastgesteld feit,
  misdrijf, inbreuk), **handeling** (vaststelling, raadgeving, waarschuwing, beslissingen),
  **neerslag** (stuk, proces-verbaal, controleverslag) en **maatregel** (beveiligingsmaatregel,
  herstelmaatregel) — en *de beslissing is de handeling, het bestuursdocument is de neerslag ervan*.
  Als gevolg van D2 verwijst *bestuurlijke herstelbeslissing* nu met een `relatedMatch` (geen
  `closeMatch` meer) naar het documenttype.
  **Voorstel.** Nieuwe begrippen: *stuk*, *proces-verbaal*, *verslag van vaststelling*,
  *controleverslag* en *administratief verslag*, met een `exactMatch` naar het VHP-documenttype;
  *raadgeving*, *waarschuwing* en *aanmaning* als handelingen, met een `relatedMatch` naar het
  documenttype (D2). Elk heeft eigen regels (Kaderdecreet, art. 9, §2–§5 voor het pv en de verslagen; art. 10 voor de
  raadgeving en de waarschuwing; art. 49 voor de aanmaning), dus wellicht klassen (R18).
  De *hoedanigheid van agent of officier van gerechtelijke politie* (art. 8) wordt een apart begrip,
  los van de hoedanigheid in de VHP-betekenis. Beslist op 10/12/2026: de begrippen staan in de
  thesaurus, met een definitie afgeleid uit het artikel dat ze regelt (*stuk* uit het glossarium
  van het VHP); *proces-verbaal* en de drie verslagen met `broader` *bestuursdocument*. Of ze klassen
  worden (R18), volgt in fase 2. **Status:** beslist.
- **D2. SKOS-mappings.** Beslist op 08/12/2026: `exactMatch` voor hetzelfde soort ding met dezelfde
  omvang; `broadMatch` of `narrowMatch` voor hetzelfde soort ding, ruimer of enger; `relatedMatch`
  voor een ander soort ding (een instantie en een rol, een handeling en een documenttype);
  `closeMatch` wordt niet meer gebruikt. Het sjabloon in de kop van de TTL aanpassen. Afgewezen:
  `closeMatch` voor begrippen van dezelfde soort (eerste voorstel).
- **D3. Vastgesteld feit.** Voorstel: definitie zonder "oordeel" (de bewijskracht van het pv geldt "voor de
  feitelijke vaststellingen", art. 9, §4): "gedraging of toestand die een toezichthouder heeft
  vastgesteld en als misdrijf, inbreuk of normschending kwalificeert". *Soort vastgesteld feit* wordt
  één codelijst; nu staan de soorten deels onder *vastgesteld feit*, deels onder *gedraging*.
  *Vaststelling* scheiden in de handeling (waarnemen) en het vastgelegde resultaat. Beslist op
  08/12/2026 (K4): meerdere vaststellingen, op verschillende tijdstippen, kunnen bij hetzelfde
  vastgesteld feit horen (A2).
  **Beslist op 10/12/2026:** de voorgestelde definitie, met de doorgifte aan het VHP in de scopeNote;
  geen eigen codelijst voor de soort, die is de VHP-waarde (`VastgesteldFeitSoortEnum`), en misdrijf,
  inbreuk en normschending blijven onder *gedraging* zoals in de wet; *vaststelling* blijft één
  begrip, de scopeNote zegt dat het woord zowel het waarnemen als het vastgelegde aanduidt, en het
  model scheidt die twee in de datavoorbeelden (observatie en resultaat). Afgewezen: een eigen
  codelijst; een tweede begrip voor het resultaat (*bevinding*), dat een eigen vondst zou zijn.
- **D4. Controle en zelfcontrole.** *Zelfcontrole* heeft twee betekenissen: de metingen van de
  exploitant (het begrip) en het nakijken ervan door de toezichthouder (een soort controle in het
  domeinmodel, zonder begrip). *Zelfcontrole* heeft geen `broader` en geen `topConceptOf`. Voorstel
  voor de datavoorbeelden: één controle per exploitatie, met een of meer aanleidingen en
  inspectietypes.
  **Beslist op 10/12/2026:** *zelfcontrole* wordt een topconcept; het nakijken ervan krijgt geen
  eigen begrip, het is een controle met dat kenmerk (of het een inspectietype wordt, volgt bij de
  datavoorbeelden); uitgangspunt voor de datavoorbeelden is één controle per bezoek aan een
  exploitatie, met een of meer aanleidingen en inspectietypes. Afgewezen: één controle per
  inspectietype of per installatie.
  **Verfijnd op 11/12/2026** (B19, B20): voorbereiding, terreinbezoek en verwerking op kantoor zijn
  één controle, en een terreincontrole kan meer dan één bezoek hebben; het nakijken van de
  zelfcontrole is geen soort controle, maar gebeurt binnen een administratieve controle of een
  terreincontrole.
- **D5. Afwijkingen tegenover het VHP.** Beslist op 08/12/2026: een hersteldossier heeft in het VHP
  precies één `adressantId`, dus bij meerdere overtreders meerdere hersteldossiers; dat komt in de
  scopeNote. Het begrip *adressant* staat in de thesaurus, met de definitie uit het glossarium van het VHP (10/12/2026). Het VHP vraagt bij een rechtsbrononderdeel een Codex-document en
  -artikel (C6). Een tabel van ELI naar Codex-artikel aanleggen. Beslist op 10/12/2026 (C6): een
  bijzondere vergunningsvoorwaarde of een RUP-voorschrift heeft geen Codex-artikel; we verwijzen naar
  het artikel van het decreet dat de voorwaarde of het voorschrift afdwingbaar maakt, en de voorwaarde
  of het voorschrift komt als tekst in `omschrijving`, zoals het VHP vraagt voor lokale regelgeving.
  **Status:** beslist; de tabel van ELI naar Codex-artikel wordt aangelegd bij het eerste datavoorbeeld
  met een rechtsbrononderdeel.
- **D6. Definities.**
  - *Overtreder*: "betrokken bij" dekt ook de klager; liever art. 27, §1: wie het feit "uitgevoerd, er
    opdracht toe gegeven of er medewerking aan verleend" heeft.
  - *Handhavingsbeslissing*: de onmiddellijke inning is een beslissing van de toezichthouder
    (art. 87); *sepot* is dubbelzinnig (parket of bestuurlijk sepot).
  - *Handhavingsdossier*: beslist op 08/12/2026: één begrip met de VHP-betekenis (1:1 per VHP-id);
    ons nummer, de sluitdatum en de koppeling met het stamdossier zijn eigenschappen ervan. De
    procesregels (afbakening, aantallen, levenscyclus) blijven in de scopeNotes, ook bij
    maatregelendossier, bestuursdocument en taak. Afgewezen: de procesregels naar het beslisdocument
    verhuizen.
  - *Hoedanigheid*: voorstel (A5): de engere begrippen gedefinieerd als hoedanigheid, de VHP-rollen
    als rol. Tot dan staan de engere begrippen (eigenaar, architect, …) nog als persoon gedefinieerd
    onder *hoedanigheid*, en verwijzen *vermoedelijke overtreder* en *andere belanghebbende* met een
    `exactMatch` naar een VHP-rol terwijl hun definitie een belanghebbende beschrijft; dat klopt pas
    met de definitie "rol van een belanghebbende die …". *Stamdossier*: zie A4.
  - *GPBV-installatie* `broader` *installatie*: indeling tussen definities uit twee bronnen.
  - **Beslist op 10/12/2026:** *overtreder* naar art. 27, §1 (uitgevoerd, opdracht gegeven of
    medewerking verleend), uitgebreid tot de normschending (art. 47). *Handhavingsbeslissing* in de
    betekenis van het VHP: een beslissing van de beboetingsinstantie (bestuurlijke vervolging,
    bestuurlijk sepot of opsporingsonderzoek) of van de toezichthouder bij een onmiddellijke inning;
    het verborgen label *beslissing van het parket* vervalt (zie A13). Het sepot van het VHP is het
    bestuurlijk sepot (`exactMatch`), technisch of opportuniteitssepot (`TypeSepotEnum`, nu ook in
    `vhp.ttl`). De zeven engere begrippen van *hoedanigheid* zijn als hoedanigheid gedefinieerd;
    *vermoedelijke overtreder* en *andere belanghebbende* als rol van een belanghebbende.
    *GPBV-installatie* blijft onder *installatie*, de scopeNote noemt de twee bronnen. Afgewezen: de
    ruimere betekenis van *handhavingsbeslissing* (parket en beboetingsinstantie); `relatedMatch` in
    plaats van een nieuwe definitie voor de rollen.
- **D7. Kleine punten.**
  - *Kadastraal perceel* is `related` *hoedanigheid*: bedoeld is wellicht *locatie*.
  - *Vergunninghouder*: "van een begin- tot een einddatum", terwijl een omgevingsvergunning voor
    onbepaalde duur geldt (Omgevingsvergunningsdecreet, art. 68); verwijs liever naar de overdracht
    (art. 79).
  - *Klasse*: VLAREL kent geen klassen van erkenningen; *indelingsklasse* als voorkeursterm.
  - *Handeling* (VCRO): *stedenbouwkundige handeling* als voorkeursterm.
  - *Inspecteur*: altLabel van *toezichthouder*, botst met de *stedenbouwkundige inspecteur*; maak er
    een hiddenLabel van.
  - *Inperkende maatregel*: `related` *publieke herstelmaatregel* (art. 48, §4, art. 52).
  - *Normschending*: de lokale teksten duiden er geen aan; vermelden in de scopeNote.
  - *Hoge- en lagedrempelinrichting*: de definities staan als letterlijk, maar zijn licht herschreven.
  - *Attest van doorhaling* (art. 85, §3) naast het attest van uitvoering: opgenomen op 10/12/2026.
  - DABM art. 16.1.1: de lokale kopie geldt tot 02/12/2026; opnieuw ophalen.
  - Vorm: definities nu eens met, dan zonder lidwoord; altLabels die alleen een meervoud zijn;
    `narrower` bij slechts enkele hiërarchieën.
  - **Beslist op 10/12/2026:** *klasse* blijft de voorkeursterm (*indelingsklasse* staat in geen
    enkele regelgeving en zou een eigen term zijn; afgewezen); *stedenbouwkundige handeling* wordt
    de voorkeursterm, met *handeling* als synoniem (de IRI blijft); *inspecteur* een verborgen label
    van *toezichthouder*; hoge- en lagedrempelinrichting woord voor woord uit het
    samenwerkingsakkoord; *kadastraal perceel* `related` *locatie*; *vergunninghouder* zonder begin-
    en einddatum (art. 68 en 79 in de scopeNote); *inperkende maatregel* `related` *publieke
    herstelmaatregel*; *normschending*: nagekeken, geen tekst in onze bronnen wijst normschendingen
    aan. Vorm: een letterlijke definitie blijft zoals de bron ze schrijft, een afgeleide begint
    zonder lidwoord, in het enkelvoud (regel in de kop van de TTL); geen `narrower` meer. Het DABM
    is op 10/12/2026 opnieuw opgehaald: alleen art. 16.1.1 is gewijzigd, de gebruikte definities
    niet.
- **D8. Stamdossier in het model.** Beslist op 08/12/2026: het stamdossier is een eigen soort
  dossier, geen `dossier:Dossier` (OSLO Dossier groepeert stukken; het stamdossier groepeert
  activiteiten en andere dossiers) en geen zaak, en het sluit nooit. Een klacht zonder gekende bron bestaat zonder
  stamdossier en wordt later gekoppeld. Nieuw begrip *exploitatielocatie*, met de definitie uit RIEPR. Waaraan het stamdossier hangt, blijft open (A4).
- **D9. Instrumenten van de business.** De business werkt met een lijst van 28 instrumenten, één per
  template (raadgeving, waarschuwing, aanmaning, herstelbevel met dwangsom, beveiligingsbevel met
  dwangsom en bestuursdwang, …), met per instrument de instantie (toezichthouder, herstelinstantie of
  beide) en het artikel. Die termen wijken soms af van de wet (*intentiebrief* voor de kennisgeving van
  het voornemen, art. 53) en van het VHP (dat een herstelbevel met dwangsom doorgeeft als
  hersteldossierbeslissing *herstelbevel* met `dwangsom.aanwezig`).
  **Beslist op 10/12/2026:**
  - Voor de **instrumenten van deze lijst** is de term van de business de voorkeursterm
    (`skos:prefLabel`), bij uitzondering op de regel van 03/12/2026 (eerst regelgeving). Voor alle
    andere begrippen blijft de volgorde wet, business, VHP.
  - De wettelijke term en de VHP-term worden `skos:altLabel`; de scopeNote zegt welke term uit de wet
    en welke uit het VHP komt ("Wettelijke term: … VHP: …"). Het artikel staat in `dc:source`, de
    koppeling naar het VHP-begrip in een SKOS-mapping (D2).
  - Elke combinatie met een eigen template wordt een eigen begrip, smaller dan de bouwsteen
    (*herstelbevel met dwangsom* `broader` *herstelbevel*, `related` *dwangsom*). De scopeNote zegt hoe
    de combinatie naar het VHP gaat (beslissing en kenmerken).
  - *Bestuurlijk herstelbevel* en *bestuurlijk beveiligingsbevel* (de wettelijke termen) worden
    *herstelbevel* en *beveiligingsbevel*; de IRI blijft.
  - Of de lijst in het model een **codelijst van de applicatie** wordt (soort instrument of template),
    volgt in fase 2. Het VHP heeft deze indeling niet, dus een eigen lijst is te verantwoorden, zolang
    de doorgifte de VHP-codes en -kenmerken gebruikt. Dat is geen terugkeer van het begrip
    *instrument* (vervallen op 02/12/2026): de lijst blijft een indeling van beslissingen en
    bestuursdocumenten.
  - Afgewezen: *alleen de bouwstenen opnemen* (herstelbevel, dwangsom, bestuursdwang): de business
    moet in één oogopslag zien welke combinatie, en dus welk template, gebruikt is. *De wettelijke
    term als voorkeursterm voor alle begrippen*: de business herkent haar instrumenten dan niet.
- **D10. Beroep.** **Beslist op 10/12/2026:** één begrip *beroep*, met een smaller begrip per soort
  beslissing waartegen het loopt, omdat de wet daar de instantie en de termijn aan hangt: tegen een
  bestuurlijke herstelbeslissing (art. 98, 102/2), tegen een herstelschikking (art. 102/2) en tegen een
  bestuurlijke beveiligingsbeslissing (art. 68, 102/2). Wie in beroep gaat (exploitant of derde) is een
  gegeven bij het beroep, geen soort. De VHP-indeling (*administratief* of *gerechtelijk beroep
  aangetekend*, `SoortVervolgstapEnum`) komt als mapping; *beroepsbeslissing* is een eigen begrip.
  Afgewezen: de indeling van de business naar wie in beroep gaat (exploitant of derden) als soort.
- **D11. VCRO-begrippen en gedraging schrappen.** Uit de review van de thesaurus van 22/12 en
  23/12/2026.
  **Voorstel:**
  - ***Functie*** (VCRO, art. 1.1.2, 5°: het feitelijk gebruik van een onroerend goed) schrappen.
    Geen use case, werkdocument of ander begrip gebruikt het, en het woord botst met de functie van
    een persoon (bv. een contactpersoon in RIEPR). Zoals de VCRO-begrippen van 08/12/2026 komt het
    terug zodra een use case of datavoorbeeld het nodig heeft, bv. een functiewijziging zonder
    vergunning als vastgesteld feit.
  - ***Gedraging*** (Kaderdecreet, art. 2, 12°) schrappen. *Inbreuk*, *misdrijf* en *normschending*
    komen onder *vastgesteld feit* (`skos:broader`), zoals in de VHP-codelijst
    `VastgesteldFeitSoortEnum`, waar ze de soorten van een vastgesteld feit zijn; hun `skos:related`
    met *vastgesteld feit* vervalt. Hun wettelijke definitie blijft letterlijk ("de gedragingen
    die …"); een scopeNote zegt dat ze in de thesaurus als soort van vastgesteld feit staan, terwijl
    het Kaderdecreet ze als gedraging definieert, ook vóór iemand ze vaststelt.
  - Afgewezen: *gedraging* behouden als bovenliggend begrip: de business gebruikt het woord niet, en
    voor de applicatie bestaan de drie begrippen alleen als soort van een vastgesteld feit.
  - ***Ruimtelijk kwetsbaar gebied***, ***stedenbouwkundig voorschrift***,
    ***bestemmingsvoorschrift***, ***stedenbouwkundige ambtenaar*** en ***constructie*** (VCRO, art.
    1.1.2 en 4.1.1) schrappen (23/12/2026). Ze zijn eigen aan de VCRO en geen use case gebruikt ze;
    ook zij komen terug zodra een use case of datavoorbeeld ze nodig heeft. De stedenbouwkundige
    ambtenaar is geen breder begrip van de stedenbouwkundige inspecteur, maar een andere functie.
  - ***Stedenbouwkundig misdrijf*** en ***stedenbouwkundige inbreuk*** schrappen (23/12/2026):
    *misdrijf* en *inbreuk* volstaan. Hun scopeNote krijgt één zin met de verwijzing naar de lijst in
    de VCRO (art. 6.2.1 voor de misdrijven, art. 6.2.2 voor de inbreuken); de boetebedragen vervallen.
    De `skos:related` van *stakingsbevel* met *stedenbouwkundig misdrijf* vervalt.
  - De zes opgeheven VCRO-begrippen (*stakingsbevel*, *last onder dwangsom*, *minnelijke schikking*,
    *verbalisant ruimtelijke ordening*, *gewestelijke entiteit*, *Hoge Raad voor de
    Handhavingsuitvoering*) blijven, ook al vallen dossiers van vóór 1/4/2026 buiten de scope: ze
    verwijzen wie de oude term gebruikt naar de nieuwe.
  - **Open (24/12/2026): blijft *stedenbouwkundige handeling* een eigen begrip naast *exploitatie*, of
    gaat ze op in de definitie van *exploitatie*?** De beslissing van 23/12/2026 (twee verschillende,
    maar verwante begrippen) is daarmee weer een van twee opties.
    - **Vaststaand.** Een stedenbouwkundige handeling (VCRO, art. 1.1.2, 7°) heeft ruimtelijke
      implicaties en vraagt geen exploitant. Een exploitatie heeft een exploitant en *kan* een
      milieueffect hebben; dat effect is geen voorwaarde (24/12/2026). Voor beide kan een
      omgevingsvergunning nodig zijn, en ze kunnen samen in één project zitten: het
      Omgevingsvergunningsdecreet (art. 2, 8°) noemt ze naast elkaar als onderdelen van een project.
      Een controle kan over beide gaan.
    - **Optie 1: ernaast laten bestaan.** Twee begrippen, verwant (`skos:related`), geen synoniemen en
      geen van beide enger dan het andere. Een stal bouwen is een stedenbouwkundige handeling, de stal
      uitbaten een exploitatie.
      - *Voor:* volgt de regelgeving en RIEPR; wie zonder vergunning bouwt, is daarom nog geen
        exploitant.
      - *Tegen:* twee begrippen voor wat gecontroleerd wordt; het stamdossier (A4) en de controle
        moeten naar allebei kunnen verwijzen.
      - *Gevolg:* de thesaurus blijft zoals ze is.
    - **Optie 2: laten opgaan in *exploitatie*.** De definitie van *exploitatie* wordt verruimd, zodat
      ze ook werkzaamheden, wijzigingen of activiteiten met ruimtelijke implicaties omvat.
      - *Voor:* één begrip voor wat gecontroleerd wordt, waaraan controle en stamdossier kunnen hangen.
      - *Tegen:* wijkt af van het DABM (art. 5.1.1, 5°) en van RIEPR, waar een exploitatie altijd een
        exploitatielocatie en een proces heeft; het onderscheid tussen bouwen en uitbaten verdwijnt
        uit de begrippen.
      - *Gevolg:* de definitie mag geen exploitant meer eisen; *stedenbouwkundige handeling* vervalt
        als eigen begrip, en *handeling* als synoniem ervan; de verwijzing naar `riepr:Exploitatie`,
        de relaties, en de teksten van *controle*, *exploitant* en *terreinobject* (D13) worden
        herbekeken.
    - **Tot de keuze gemaakt is**, blijven beide begrippen in de thesaurus staan, met een
      `skos:related` naar elkaar. Waaraan het stamdossier hangt, blijft een aparte vraag (A4).
  - **Definitie van *exploitatie* aangepast op 24/12/2026 (analyse):** *"de uitrol van middelen door een
    exploitant op een exploitatielocatie, die een milieueffect kan hebben."* RIEPR zegt "leidend tot een
    milieueffect". Dat is te streng: het DABM vraagt geen effect (art. 5.1.1, 5°: ook *in stand houden*
    is exploiteren), en een controle moet vaak net uitwijzen of er een effect is.
  - Gevolg van de voorgestelde schrappingen: tot de bevestiging door de business blijven die begrippen
    in de thesaurus staan, met de huidige hiërarchie.
- **D12. Stuk ruimer definiëren.** Uit de review van de thesaurus van 23/12/2026.
  - **Vraag.** Is een stuk alleen bewijs bij een feit, of elk bestand met niet-gestructureerde
    informatie: mails, documenten, foto's, audio, video, ook instrumenten en bewijzen?
  - **Voorstel.** De ruime betekenis, met deze definitie: *"document, bericht of opname met
    niet-gestructureerde informatie, dat als één geheel bewaard wordt bij een dossier, een aanleiding,
    een controle of een vaststelling, zoals een brief, een mail, een verslag, een foto, een
    geluidsopname of een video."* Daarbij:
    - **Niet gestructureerd** gaat over de inhoud: de applicatie bewaart het stuk als geheel. De
      gegevens over het stuk (soort, datum, omschrijving) zijn wel gestructureerd. Een
      analyseverslag is een stuk; de meetwaarden die eruit geregistreerd worden, zijn dat niet.
    - **Stuk is niet hetzelfde als bestand**: een stuk kan uit meer dan één bestand bestaan.
    - **Bewijs** is geen soort stuk, maar een gebruik ervan: dezelfde foto kan bij een controle zonder
      schending horen of een vastgesteld feit ondersteunen. *Bewijsstuk* wordt geen begrip.
    - **Instrumenten**: niet de beslissing zelf, maar het document waarin ze staat, is een stuk (D1).
      *Bestuursdocument* wordt daarom een enger begrip van *stuk* (nu alleen verwant), net als
      *analyseverslag* en *verslag van monsterneming*.
  - **Waarom.** De huidige definitie (VHP-glossarium en OSLO Dossier: "een eenheid van bewijs ter
    ondersteuning van een feit") dekt niet wat de use cases een stuk noemen: een mail of foto bij een
    aanleiding (UC01), een document van de exploitant of een toestemming tot betreding (UC95). Daar is
    er vaak geen feit, of nog geen.
  - **Gevolg.** We wijken af van de definitie van het VHP en van OSLO Dossier. Aan de doorgifte
    verandert niets: alleen een stuk dat als bestuursdocument, bijlage of bewijsstuk dient, gaat naar
    het VHP, met de verplichte soort en het type bestuursdocument (UC22, UC95). Een stuk bij een
    aanleiding dat de klager vermeldt, blijft in DBS (A5). In fase 2 kiezen we of `dossier:Stuk` voor
    alle stukken bruikbaar is, of alleen voor stukken die een feit ondersteunen.
  - **Afgewezen.** *De VHP-definitie behouden*, met een tweede begrip (bv. *bijlage* of *bestand*) voor
    de rest: de gebruiker moet dan bij het opladen al weten of iets bewijs wordt. *"Alle bestanden"*
    als definitie: ze zegt niet waar het stuk bij hoort, en valt samen met het technische bestand.
  - **Status:** voorstel. Tot de beslissing blijft de definitie in de thesaurus zoals ze is.
- **D13. Terreinobject ruimer afbakenen.** Uit de review van de thesaurus van 23/12/2026.
  - **Vraag.** Is een terreinobject alleen een systeem uit RIEPR op een exploitatielocatie, of elk
    fysiek object dat voor de inspectie van belang is?
  - **Beslist op 23/12/2026 (analyse):** de ruime betekenis.
    - **Ook buiten een exploitatie.** Ook een object waarvoor alleen een stedenbouwkundige vergunning
      geldt, is een terreinobject, bv. een zonevreemde woning of een verharding zonder exploitant.
      "Van een exploitatie" is dus geschrapt in de definitie.
    - **Ongeacht vergunning of register.** Een object hoeft niet vergund te zijn en niet in RIEPR voor
      te komen, bv. een stal die zonder vergunning gebouwd is. Het criterium is het belang voor de
      inspectie.
    - **Ook verplaatsbare en tijdelijke objecten**, bv. een mobiele breker of een afvalhoop, als de
      inspectie ze bij een volgende controle wil terugvinden. Iets eenmaligs wordt in de vaststelling
      beschreven.
    - **RIEPR blijft als voorbeeld van één bron** in de scopeNote staan (installatie, emissiepunt,
      onttrekkingspunt, uitwisselpunt, meetpunt en filter), en bakent het begrip niet meer af.
    - **Relaties.** *Terreinobject* wordt ook verwant (`skos:related`) met *stedenbouwkundige
      handeling* en *locatie*. De bestaande relaties blijven: verwant met *ingedeelde inrichting of
      activiteit*, breder dan *installatie* en *emissiepunt*.
    - ***Constructie*** wordt geen enger begrip van *terreinobject*; het voorstel om het te schrappen
      (D11) blijft.
    - **Beheer.** De inspectie beheert de terreinobjecten buiten RIEPR zelf. Emissiepunten komen nog
      altijd alleen uit RIEPR of TOBE (A19).
  - **Waarom.** Een controle kan ook over een stedenbouwkundige handeling gaan, en die is in de
    huidige thesaurus geen exploitatie (keuze open sinds 24/12/2026, D11). Met de vorige definitie viel een
    object bij zo'n controle buiten het begrip.
  - **Afgewezen.** *Alleen ingedeelde inrichtingen of activiteiten, ook buiten RIEPR*: dan vallen
    objecten met alleen een stedenbouwkundige vergunning er nog altijd buiten. *De verwijzing naar
    RIEPR schrappen*: de afstemming met RIEPR blijft nuttig. *Constructie behouden als enger begrip*:
    geen use case gebruikt het. *Definitie "fysiek object op een locatie dat voor de inspectie van
    belang is, …"*: te eng.
  - **Open.** Vallen ook activiteiten onder het begrip, en hoe verhoudt het zich dan tot *exploitatie*?
    Dat wordt nagevraagd.
  - **In de thesaurus.** De definitie en de scopeNote zijn aangepast (23/12/2026). De nieuwe relaties
    met *stedenbouwkundige handeling* en *locatie* zijn beslist, maar nog niet toegevoegd.
- **D14. Actiepunt aanscherpen.** Uit de bespreking van de analysetekst (1.3.5) op 23/12/2026.
  - **Vraag.** Waaruit ontstaat een actiepunt, waaraan hangt het, en wanneer is het afgesloten?
  - **Voorstel.** Deze definitie: *"actie die een toezichthouder op basis van een of meer
    vaststellingen van een belanghebbende vraagt, uit te voeren binnen een termijn, en waarvan de
    uitvoering wordt opgevolgd"*. In de scopeNote:
    - **Plaats.** Een actiepunt hangt aan het stamdossier en heeft één belanghebbende als
      verantwoordelijke. *Inspectiedossier* is geen begrip.
    - **Meedelen.** Een actiepunt kan in nul of meer bestuursdocumenten worden meegedeeld, bv. als
      bijlage bij een waarschuwing of aanmaning.
    - **Uitvoeringstermijn**, niet *streefdatum*: een duur of een vaste datum. Een duur loopt vanaf de
      kennisgeving.
    - **Afsluiten met een uitkomst**: *nageleefd*, *niet nageleefd* of *vervallen*. De eerste twee
      vragen een vaststelling in een controle, op het terrein of administratief; dat hoeft geen
      hercontrole te zijn. *Vervallen* vraagt een reden. Een verstreken termijn sluit het actiepunt
      niet, maar geeft een signaal.
    - **Tijdig of te laat** volgt uit de datum van uitvoering, als die gekend is; anders is het onbekend.
    - **Nieuwe termijn.** Na niet-naleving komt er een nieuw actiepunt dat naar het vorige verwijst.
      Bij een schriftelijk overeengekomen verlenging schuift de termijn van hetzelfde actiepunt mee
      (deel E, 03/12/2026).
    - Een actiepunt is geen maatregel (die staat in een eigen beslissing), geen taak (die is intern)
      en geen vervolgstap.
  - **Waarom.** De huidige definitie ("opdracht … die volgt uit een bestuursdocument") past niet bij
    actiepunten uit een controleverslag of een interne opvolging (deel E, 03/12/2026), en *opdracht* is
    te sterk voor een raadgeving, die een advies is.
  - **Gevolg.** De scopeNote van *taak* noemt een actiepunt nog een opdracht die uit een
    bestuursdocument volgt: aan te passen. In UC09 (stap 9) kan een niet-uitgevoerd actiepunt nu ook
    open blijven: die weg vervalt.
  - **Afgewezen.** *Aan het handhavingsdossier hangen*: een raadgeving opent er geen. *Het actiepunt
    open laten bij niet-naleving*: dan is niet zichtbaar of de oorspronkelijke termijn gehaald is.
    *Een aparte uitkomst "te laat nageleefd"*: die volgt al uit de datums.
  - **Status:** voorstel. Tot de beslissing blijft de definitie in de thesaurus zoals ze is.
- **D15. Inspectietype aanscherpen; thema als begrip.** Uit de bespreking van de analysetekst (1.3.6)
  op 23/12/2026.
  - **Vraag.** Is een inspectietype de werkvorm zelf, hoe verhoudt het zich tot thema en project, en
    wanneer is een exploitatie volgens een inspectietype gecontroleerd?
  - **Voorstel.** Deze definitie: *"afgebakend onderwerp van een controle, binnen een thema, dat
    bepaalt wat de toezichthouder nagaat en met welke werkvormen"*. In de scopeNote:
    - Heette vroeger *actiecode*. Een controle kan meerdere inspectietypes hebben.
    - **Werkvormen.** Een inspectietype heeft nul of meer werkvormen: leidraad, formulier of
      monsterneming. Wetgeving is het toetsingskader, geen werkvorm. *Werkvorm* wordt geen begrip.
    - **Thema.** Een inspectietype hoort bij precies één subthema, en dat bij één thema, zodat
      rapporten niet dubbel tellen. *Thema* wordt een nieuw begrip: *"inhoudelijk domein waarin
      inspectietypes worden ingedeeld, onderverdeeld in subthema's"*, met een beheerde codelijst.
    - **Project** blijft geen begrip, maar een inspectietype met een einddatum (03/12/2026).
    - **Gecontroleerd volgens.** Een exploitatie is volgens een inspectietype gecontroleerd als het
      inspectietype afgehandeld is binnen een afgesloten controle. De datum van de afhandeling telt,
      niet die van de afsluiting.
    - De tekst over actief en niet-actief en over de handhavingsprioriteiten blijft staan.
  - **Waarom.** De huidige definitie ("vaste werkwijze voor een soort controle") botst met een controle
    die meerdere inspectietypes heeft. Het inspectietype zegt *wat* nagegaan wordt, de werkvorm *hoe*.
    De datum van afsluiting kan weken later vallen, bv. door het wachten op analyseresultaten.
  - **Gevolg.** UC02 en UC07 gebruiken *thema* als synoniem van inspectietype: aan te passen.
  - **Afgewezen.** *Project als eigen begrip*: de einddatum volstaat. *Meerdere subthema's per
    inspectietype*: rapporten tellen dan dubbel. *Geplande inspectietypes meetellen*: een gepland
    inspectietype kan op het terrein overgeslagen worden.
  - **Status:** voorstel. Tot de beslissing blijft de definitie in de thesaurus zoals ze is.
- **D16. Analyseopdracht aanscherpen.** Uit de bespreking van de analysetekst (1.3.7) op 23/12/2026.
  - **Vraag.** Wat omvat één analyseopdracht, wanneer ontstaat ze, en wat bewaart DBS ervan?
  - **Voorstel.** Deze definitie: *"opdracht aan een laboratorium om één monster te analyseren op een of
    meer parameters"*. In de scopeNote:
    - Hoort bij een terreincontrole en wordt vooraf (UC04) of ter plaatse (UC08) aangemaakt.
    - Een monster kan meerdere analyseopdrachten hebben, bv. bij een tweede laboratorium of een
      tegenanalyse. Het monsternamenummer identificeert het monster, niet de opdracht.
    - TOBE is de bron; DBS bewaart de verwijzing.
    - **Toetsing.** RIGHA en TOBE toetsen de resultaten aan de lozingsnormen, DBS niet (B8). DBS neemt
      de resultaten en de toetsing over als alleen-lezen gegevens, met het analyseverslag als stuk. De
      toezichthouder maakt daarop de vaststelling, ook bij naleving.
    - **Metingen** bij de monsterneming, bv. het debiet, staan in TOBE. Andere metingen, bv.
      EMS-metingen, staan in DBS als themaspecifieke gegevens.
  - **Waarom.** De huidige definitie zegt niet hoeveel monsters een opdracht omvat. De verdeling volgt
    het principe *bestaande databronnen eerst* (§0).
  - **Gevolg.** UC11 (stap 3) en het releaseplan gaan uit van een toetsing in DBS: aan te passen.
  - **Afgewezen.** *Toetsing in DBS*: RIGHA en TOBE doen dat zelf. *"Volgt uit een terreincontrole"*: de
    opdracht kan al vóór het bezoek klaarstaan.
  - **Open (uitgesteld op 23/12/2026).** Is een emissiepunt verplicht, of volstaat de plaats van de
    monsterneming? UC04 (1a) maakt nu altijd een emissiepunt aan in TOBE.
  - **Status:** voorstel. Tot de beslissing blijft de definitie in de thesaurus zoals ze is.

Verwerkt uit de review van 07/12/2026 (08/12/2026): Seveso-indeling als breder begrip van hoge- en
lagedrempelinrichting; voorlopig geschrapte VCRO-bouwtermen en *aannemer* (deel E).

---

## 6. Deel E: beslist

Kort, met de datum. De volledige afweging staat in de git-geschiedenis van het
[begrippenvoorstel](thesaurus-voorstel.md) en de [afstemming met het VHP](vhp-afstemming.md).

### Begrippen en definities

| Datum | Beslissing |
|---|---|
| 02/12/2026 | *Vaststelling* en *vastgesteld feit* zijn geen synoniemen: een vaststelling is wat een toezichthouder waarneemt, een vastgesteld feit het oordeel daarover dat naar het VHP gaat (zie D3; definitie zonder "oordeel" sinds 10/12/2026). |
| 02/12/2026 | *Inspecteur* is een synoniem van *toezichthouder*, niet te verwarren met de stedenbouwkundige inspecteur (zie D7). |
| 02/12/2026 | Een *terreinobject* is elk fysiek object op het terrein dat voor de inspectie telt; een installatie is er één soort van. |
| 02/12/2026 | *Vergunninghouder* en *exploitant* zijn twee rollen, vaak dezelfde persoon. |
| 02/12/2026 | *Installatie* en *inrichting* overlappen zonder hiërarchie: een installatie is een inrichting als de indelingslijst ze omschrijft (DABM, art. 5.1.1, 9°). De installatie van het domeinmodel is een GPBV-installatie. |
| 02/12/2026 | Een vergunning wordt verleend voor de **exploitatie** van een ingedeelde inrichting of activiteit (DABM, art. 5.2.1). *Vergund* is een eigenschap van de exploitatie. |
| 02/12/2026 | Een *controle* is een afgebakende handeling van toezicht (`broader` *toezicht*). |
| 02/12/2026 | *Instrument* vervalt; het begrip heet *bestuursdocument*, met alle 42 types van `TypeBestuursdocumentEnumV3`. |
| 02/12/2026 | *Herstelactie* vervalt; de VHP-termen worden gevolgd. Het type van een maatregel volgt `SoortMaatregelEnum`; de *dwangsom* is een eigenschap van een beslissing. |
| 02/12/2026 | *Normschending* is een soort vastgesteld feit; *naleving* gaat niet naar het VHP. (*Dreigende schending*: zie A1.) |
| 03/12/2026 | Bron van een definitie: eerst regelgeving, dan een bestaand model of register, dan de business. Waar geen bron een definitie geeft, stellen we er zelf een voor; de scopeNote zegt dat ze afgeleid is. *Proactief* en *reactief* zijn geen begrip. |
| 03/12/2026 | Het domeinmodel noemt *inspectiedossier* wat het VHP een *handhavingsdossier* noemt; de VHP-term staat in de thesaurus, *inspectiedossier* als verborgen label. |
| 03/12/2026 | De zelfcontrole van de exploitant is geen controle; het nakijken van de resultaten door een toezichthouder wel, net als het nagaan van een herstelmelding (art. 72). |
| 03/12/2026 | *Overtreder* (afgeleid uit het Kaderdecreet, VCRO-definitie als historyNote) en *vermoedelijke overtreder* (de VHP-rol) zijn allebei begrippen (zie D6). |
| 03/12/2026 | *Hoedanigheid*: de rollen van het VHP plus een vaste lijst die *andere belanghebbende* verfijnt (*vervangen op 08/12/2026*, zie hieronder en A5). |
| 03/12/2026 | *Risicoklasse* is een eigen inschatting per exploitatie, los van klasse 1/2/3 (zie A11). |
| 04/12/2026 | Opvragen van informatie bij externen is een stap binnen een controle, geen reden van een aanleiding. |
| 08/12/2026 | Aanleiding: soort (volgens planning, klacht, melding, incident), meerdere aanleidingen per controle; *geplande controle* geschrapt. |
| 08/12/2026 | Routinematig (proactief) of niet-routinematig (reactief) is een kenmerk van de **controle**, afgeleid uit haar aanleidingen: routinematig bij *volgens planning*, niet-routinematig bij een klacht, melding of incident, beide als ze uit beide volgt (Omgevingshandhavingsbesluit, bijlage 5, art. 4 en 6). |
| 08/12/2026 | Vier lagen: feit, handeling, neerslag, maatregel; de beslissing is de handeling, het bestuursdocument de neerslag (D1). Regel voor de SKOS-mappings naar het VHP, zonder `closeMatch` (D2). |
| 08/12/2026 | Procesregels (afbakening, aantallen, levenscyclus) blijven in de scopeNotes van de thesaurus (D6). |
| 08/12/2026 | *Handhavingsdossier* heeft één betekenis, die van het VHP (D6). *Dreigende schending* is geen soort vastgesteld feit (A1). |
| 08/12/2026 | Het stamdossier is een eigen soort dossier dat nooit sluit; een klacht zonder gekende bron bestaat zonder stamdossier en wordt later gekoppeld; nieuw begrip *exploitatielocatie* (D8). Waaraan het hangt, blijft open (A4). |
| 08/12/2026 | Belanghebbende, VHP-rol en hoedanigheid zijn drie aparte dingen: één VHP-rol per feit, 0..n hoedanigheden (A5). |
| 08/12/2026 | Voorlopig geschrapt (review van 07/12/2026): de VCRO-termen *bouwvolume*, *herbouwen*, *hoofdzakelijk vergund*, *onderhoudswerk*, *publiciteitsinrichting*, *stabiliteitswerk*, *verbouwen*, *verkavelen*, *verkrot*, *zonevreemde constructie* en *vergunningenregister*, en de hoedanigheid *aannemer*. Ze komen terug zodra een use case of datavoorbeeld ze nodig heeft. |
| 10/12/2026 | Nieuwe begrippen uit het Kaderdecreet, met een definitie afgeleid uit het artikel dat ze regelt: *stuk*, *proces-verbaal*, *verslag van vaststelling*, *controleverslag*, *administratief verslag*, *raadgeving*, *waarschuwing*, *aanmaning*, *hoedanigheid van agent of officier van gerechtelijke politie* (D1), *handhavingsverzoek* (A6), *bestuurlijk beveiligingsbevel* en *bekrachtiging* (A12), *adressant* (D5) en *attest van doorhaling* (D7). |
| 10/12/2026 | Begrippen uit het domeinmodel en de use cases toegevoegd, met een definitie uit de regelgeving of een model (letterlijk of afgeleid): *maatregel* (breder dan *beveiligingsmaatregel* en *publieke herstelmaatregel*), *vestigingseenheid*, *vergunde toestand*, *rubriek*, *advies* (voorstel: het advies in de vergunningsprocedure), *autorisatie* en *aanwezigheid van een stof* (REACH), *emissiegrenswaarde*, *lozingsnorm*, *monsterneming*, *monster* (synoniem *staal*), *recipiënt*, *verslag van monsterneming* (synoniem *monsternameverslag*) en *analyseverslag*. Niet opgenomen: *natuurlijke persoon*, *rechtspersoon* (gegevens uit MAGDA en de VKBO) en *stukonderdeel* (modelterm). |
| 10/12/2026 | Instrumenten van de business: hun term is de voorkeursterm, met de wettelijke en de VHP-term als synoniem; een begrip per combinatie met een eigen template (D9). Beroep: een begrip per soort beslissing waartegen het loopt (D10). |
| 10/12/2026 | D3, D4, D6 en D7 beslist en verwerkt: nieuwe definities van *vastgesteld feit*, *overtreder* en *handhavingsbeslissing* (VHP-betekenis, zonder het verborgen label *beslissing van het parket*); hoedanigheden als hoedanigheid, *vermoedelijke overtreder* en *andere belanghebbende* als rol; *zelfcontrole* topconcept; *stedenbouwkundige handeling* voorkeursterm; *inspecteur* verborgen label (vervangt het synoniem van 02/12/2026); vormregel voor definities. |
| 22/12/2026 | *Programma voor routinematige controles* heet *programma voor risicogebaseerd handhaven* (businessterm; de wettelijke term blijft synoniem) en geldt voor elke exploitatie met een risicoklasse, niet alleen GPBV en Seveso (A11). Nieuwe soort aanleiding *hercontrole* (businessterm): nagaan of een eerder vastgestelde schending verholpen is, op initiatief van de inspectie; meldt de overtreder de uitvoering, dan is het een melding. *Melding* verruimd (ook dreigende hinder en de uitvoering van een actiepunt; *melding van uitvoering* is een enger begrip); *klacht* alleen over ondervonden hinder of schade. |
| 22/12/2026 | Review van de thesaurus: de *gewestelijke* en *gemeentelijke stedenbouwkundige inspecteur* zijn geen enger begrip van *herstelinstantie* meer, maar verwant met *herstelinstantie* en *toezichthouder* (ze treden volgens de business ook als toezichthouder op); definities zonder "herstelinstantie die …". *Eigenaar* is een enger begrip van *houder van een recht op het goed* (zoals A5 al zei); beide definities los van een vastgesteld feit of een maatregel. *Stedenbouwkundige handeling* houdt het synoniem *handeling*. Schrappingen van *functie* en *gedraging*: voorstel D11. |
| 23/12/2026 | *Exploitatie* en *stedenbouwkundige handeling* zijn twee verschillende, maar samenhangende begrippen (`skos:related`): voor beide kan een omgevingsvergunning nodig zijn, maar dat maakt een stedenbouwkundige handeling geen exploitatie. *Stedenbouwkundige handeling* blijft in de thesaurus (D11). (*Weer open sinds 24/12/2026*, zie hieronder.) |
| 23/12/2026 | Een *terreinobject* is niet beperkt tot RIEPR of tot een exploitatie: ook objecten met alleen een stedenbouwkundige vergunning, objecten zonder vergunning, en verplaatsbare objecten die de inspectie wil terugvinden, vallen eronder. RIEPR blijft als voorbeeld van één bron (D13). |
| 24/12/2026 | Een *exploitatie* kan een milieueffect hebben, maar dat is geen voorwaarde; de definitie wijkt daarin af van RIEPR (D11). Weer open: of *stedenbouwkundige handeling* naast *exploitatie* blijft bestaan of erin opgaat (D11). |
| 24/12/2026 | *Publieke schade* is niet beperkt tot de ruimtelijke ordening: ook schade aan het milieu (ruimer dan *milieuschade* in het DABM), hinder en gezondheidsrisico's vallen eronder. Een gemeten gevolg is niet nodig, een misdrijf, inbreuk of normschending wel; private schade valt erbuiten. Vraagt één situatie verschillend herstel, dan zijn het afzonderlijke publieke schades met elk een maatregelendossier (eigen werkregel, UC17). *Schade aan het milieu* wordt geen eigen begrip. |
| 24/12/2026 | *Vergunde rubriek* vervangt *rubriek* (nu een synoniem, met een nieuwe IRI): ze hoort bij een vergunning en specifieert mee waarvoor de inrichting of activiteit vergund is. Het gaat om de rubriek zoals vergund; na een wijziging van de indelingslijst kan de actuele rubriek verschillen. De rubriek in de lijst zelf (*indelingsrubriek*) is geen eigen begrip. |

### Afstemming met het VHP

| Datum | Beslissing |
|---|---|
| 02/12/2026 | *Belanghebbende* in de VHP-betekenis; de rollen bij een vergunning worden hoedanigheden. |
| 03/12/2026 | Eén handhavingsdossier per aanvankelijk pv of verslag van vaststelling, met zijn navolgende stukken (*vervangen op 08/12/2026*, zie hieronder). Aanleiding, taak, controle en controleverslag hangen aan het stamdossier; een klacht zonder gekende bron kan bestaan zonder stamdossier (08/12/2026, D8). Nul, één of meer maatregelendossiers per handhavingsdossier, bij publieke schade. |
| 03/12/2026 | *Aanvankelijk / navolgend* is een eigenschap van het pv en het verslag van vaststelling (`TypePvEnum`). Nieuwe feiten altijd in een aanvankelijk stuk of een waarschuwing (*aangevuld op 08/12/2026*, A1). |
| 03/12/2026 | Geen actiepunt *is* een vervolgstap. Het afsluiten van een actiepunt levert een vervolgstap op als het volgt uit een bestuursdocument dat in het VHP een beslissing is (zie de tabel hieronder). Actiepunten uit een raadgeving, een controleverslag of een interne opvolging blijven intern. |
| 03/12/2026 | Locaties volgen de registratie in het VHP en de verplichte velden van `PostLocatieDto`; een punt of begrenzing alleen als niet-gespecificeerde locatie. |
| 03/12/2026 | Oude VCRO-dossiers (stakingsbevel, last onder dwangsom, minnelijke schikking van vóór 1/4/2026) vallen buiten scope: de applicatie maakt alleen nieuwe dossiers en geeft geen oude door. |
| 03/12/2026 | De historiek per perceel komt uit de recidive-module van het VHP. Het gemeentelijk vergunningenregister is de verantwoordelijkheid van de gemeenten; de applicatie geeft niets rechtstreeks door. |
| 08/12/2026 | Een handhavingsdossier begint met het eerste stuk over nieuwe feiten: een waarschuwing, een aanvankelijk pv of een verslag van vaststelling. Een dreigende schending gaat niet naar het VHP (A1). |
| 08/12/2026 | Een feit dat blijft duren, is één vastgesteld feit; wanneer een nieuw feit ontstaat en hoe we corrigeren (A2). |
| 08/12/2026 | Afsluiten per feit in twee sporen, sanctie en herstel; de applicatie stelt de afsluiting voor, de gebruiker bevestigt (A3). |
| 08/12/2026 | Een maatregelendossier bevat alleen feiten uit zijn eigen handhavingsdossier en wordt pas aangemaakt als de feiten voor die publieke schade vastliggen. Bevestigd op 10/12/2026: het VHP laat feiten uit meerdere dossiers toe, de beperking is onze keuze (C1). (*Vervangen op 10/12/2026*, zie hieronder.) |
| 08/12/2026 | Een hersteldossier heeft in het VHP één adressant: bij meerdere overtreders meerdere hersteldossiers (D5). |
| 10/12/2026 | *Bestaand dossier zoeken* zoekt in de dossiers waartoe we in het VHP toegang hebben; een dossier van een andere entiteit buiten de applicatie gevonden: toegang aanvragen of een eigen dossier maken (C5, A2). |
| 10/12/2026 | Een bijzondere vergunningsvoorwaarde of een RUP-voorschrift: rechtsbrononderdeel naar het artikel van het decreet dat ze afdwingbaar maakt, de voorwaarde als tekst in `omschrijving` (C6, D5). |
| 10/12/2026 | Locaties: een perceel met de capakey als `objectId`, adres, gebouw en gebouweenheid met de id's van het Gebouwen- en Adressenregister; coördinaten in Lambert 72 (EPSG:31370) (C2, C3). |
| 10/12/2026 | Een maatregelendossier heeft één publieke schade, met feiten uit een of meer handhavingsdossiers, ook van een andere entiteit waartoe we toegang hebben; het wordt pas aangemaakt als de feiten voor die publieke schade vastliggen (C1, herzien; UC17). |
| 10/12/2026 | Maatregelen staan altijd in een eigen beslissing en bestuursdocument, nooit alleen in een waarschuwing, pv of verslag van vaststelling, omdat ze in het maatregelenregister moeten verschijnen (VHP-training, dia 79; UC18). |
| 10/12/2026 | *Handhavingsbeslissing* in de betekenis van het VHP: bestuurlijke vervolging, sepot en opsporingsonderzoek voert alleen een beboetingsinstantie in, een onmiddellijke inning alleen een inspectiedienst (Confluence, post Handhavingsbeslissing). Het sepot van het VHP is het bestuurlijk sepot (`exactMatch`), technisch of opportuniteitssepot; `TypeSepotEnum` nu ook in `vhp.ttl` (D6). De beslissing van het parket: A13. |

Uitkomst van een actiepunt en de vervolgstap (03/12/2026):

| Uitkomst van het actiepunt | Vervolgstap | Doorgeven |
|---|---|---|
| uitvoering vastgesteld bij controle | attest van uitvoering of doorhaling | verplicht (VHP; Kaderdecreet, art. 72 en 82, 4°, i) |
| termijn verlengd in een schriftelijke overeenkomst | overeenkomst verlenging termijn; de uitvoeringstermijn van het actiepunt schuift mee | verplicht (VHP) |
| de herstelplichtige meldt de uitvoering | melding van uitvoering | optioneel |
| uitvoering niet vastgesteld | attest van niet-uitvoering | optioneel |

### Use cases

| Datum | Beslissing |
|---|---|
| 09/12/2026 | Controleverslag: opmaken en opladen optioneel, de toezichthouder beslist; na elk bezoek aan een GPBV-installatie verplicht (A7). |
| 16/12/2026 | De groepering van transporten bij ketentoezicht heet *ketentoezichtactie*, alleen voor ketentoezicht; nieuw begrip in de thesaurus (B22). |
| 16/12/2026 | Bestaande databronnen eerst: DBS dupliceert zo weinig mogelijk gegevens en haalt op en integreert wat elders beheerd wordt (§0). |
| 16/12/2026 | Risicoklassen: geen eigen lijst in DBS; twee lijsten (GPBV en Seveso) uit het departement, op te halen bij UC84 (V28) (A11). |
| 16/12/2026 | Ingelezen dossiers worden gekoppeld op INSZ (zodra de grondslag bevestigd is), anders op het `belanghebbendeId` van het VHP, anders één keer manueel; nooit op naam. Het INSZ staat niet op het scherm (A10). |
| 16/12/2026 | De klager blijft in DBS bij de aanleiding en gaat niet naar het VHP, tenzij hij zelf bij een feit betrokken is (dan met die rol en hoedanigheid); iedereen van de entiteit ziet hem, gelogd; in de thesaurus is *klager* geen hoedanigheid meer (A5). |
| 16/12/2026 | De behandelaar van het dossier bevestigt het voorstel tot afsluiten of sluit manueel af, met een reden; de HHM krijgt een melding. De HHM kan een gesloten dossier heropenen, met een reden. Een beslissing op een gesloten dossier geeft een taak aan de behandelaar; het dossier blijft gesloten (A3). |
| 16/12/2026 | Een schriftelijke raadgeving opladen in het VHP is optioneel, als los stuk zonder handhavingsdossier, en staat in DBS standaard aan (A1). Een controleverslag opladen staat standaard uit, behalve voor een verplicht verslag zoals het GPBV-verslag (A7). |
| 16/12/2026 | DBS ondersteunt elke soort maatregel en beslissing die het VHP kent voor een toezichthouder of herstelinstantie, behalve het VHP-domein (sanctie, kennisgeving, recidive). A12 ingetrokken: de regels over de beveiliging door de toezichthouder volgen uit het Kaderdecreet; een beveiligingsmaatregel zonder schending (DABM, art. 16.1.4) blijft buiten scope tot C4 beantwoord is. |
| 16/12/2026 | Geen migratie bij de start; een migratie is optioneel en komt, als ze er komt, helemaal op het einde van het project (V27); UC02 en UC03 tonen geen historiek van vóór DBS. Wat gemigreerd of gearchiveerd wordt, volgt bij de uitfasering (A18). |
| 16/12/2026 | Iedereen van onze entiteit ziet alle handhavingsdossiers in DBS, ook van andere provincies en entiteiten en die buiten DBS geregistreerd werden; de logging (wat, wie de log inkijkt, bewaartermijn) gaat als voorstel naar de functionaris voor gegevensbescherming (A17). |
| 16/12/2026 | Beslissing van het parket: automatisch via een *beslissingsfiche parket* in het VHP (UC27), of manueel als extern stuk bij het feit (UC30); automatisch gekoppeld als er geen twijfel is; een taak voor de behandelaar van het dossier alleen bij een nieuwe beslissing via het VHP; het spoor sanctie sluit nooit vanzelf; geen lijst van soorten; een eigen begrip in de thesaurus (A13). |
| 16/12/2026 | Onze dienst is toezichthouder en herstelinstantie; DBS registreert altijd als onze eigen entiteit. DBS houdt geen bevoegdheid per gebruiker bij en dwingt niets af: iedereen kent zijn eigen bevoegdheid. Bij elke beveiligingsbeslissing stelt DBS een bekrachtiging voor (*ja*); bij *ja* wijst de beslisser de bekrachtiging toe aan een persoon, zonder overdracht; signaal op dag 10, *mogelijk vervallen* na dag 14 (A14, B11). |
| 15/12/2026 | *Handhavingsverzoek* is een soort aanleiding, naast volgens planning, klacht, melding en incident. Bij het registreren legt de applicatie de uiterste beslisdatum vast (60 dagen na de kennisgeving van het verzoek, Omgevingshandhavingsbesluit, art. 13, §3), en UC24 bewaakt ze; dat deel, met de beslissing en de doorgifte aan het VHP, geldt alleen als de toezichthouder herstelinstantie is (UC01, UC24; A6, A14). |
| 15/12/2026 | Een handhavingsverzoek krijgt een eigen use case, **UC32 Handhavingsverzoek behandelen**: ontvankelijkheid, controle, maatregelendossier met het verzoek als stuk, en de beslissing op handhavingsverzoek (herstelinstantie) of de overdracht of doorgifte aan de herstelinstantie (inspectiedienst). Reden: anders dan de andere aanleidingen gaat het rechtstreeks naar het VHP (e-learning *Handhavingsverzoeken*; A6). |
| 15/12/2026 | Planning en wettelijke termijnen: *controleplan*, *inspectieplan* en *programma voor routinematige controles* zijn begrippen; nu buiten de applicatie, later in de applicatie (UC84, releaseplan *Later*). Risicoklasse met geldigheidsperiode. *Ernstige schending* is een kenmerk van een vastgesteld feit dat een bezoek binnen zes maanden vraagt. Een wettelijke termijn is een regel met startgebeurtenis, duur en rechtsgrond; UC24 kreeg er drie bij (UC09, UC24, UC84; A11). |
| 15/12/2026 | Van themaspecifiek gegeven naar vastgesteld feit: themagegevens zijn waarnemingen over blijvende objecten (emissiepunten alleen uit RIEPR of TOBE); een vaststelling steunt op 0..n waarnemingen en heeft een van vijf oordelen (controle geen schending, dreigende schending, inbreuk, misdrijf, normschending), of nog geen; alleen de laatste drie maken een feit, dat kwalificatie, rechtsbrononderdeel en overtreders draagt; een vaststelling start vanuit een gegeven (voorgevuld) of los; het systeem stelt een bestaand feit of een eerdere dreigende schending voor (UC07, UC09, UC12, UC16, UC82; A19). |
| 15/12/2026 | Ketentoezicht: elk transport is een eigen terreincontrole met de vervoerder als stamdossier; een geplande actie groepeert ze, zonder zelf een controle te zijn. De naam (werknaam *ketentoezichtactie*) is nog niet beslist (B22; *beslist op 16/12/2026*, zie hieronder). |
| 15/12/2026 | Belanghebbenden staan op de vaststelling (optioneel, met hoedanigheid, zonder VHP-rol, voorgevuld uit de waarnemingen) en op het feit (met VHP-rol, bij een nieuw feit voorgevuld uit de vaststelling); een afwijking bij een bestaand feit wordt alleen gesignaleerd; waarschuwing en pv kiezen feiten, een raadgeving vaststellingen (UC09, UC14, UC15, UC16; A19). Een verplichte belanghebbende bij een dreigende schending: uitgesteld (B23). |
| 15/12/2026 | Een feit ligt vast vanaf het opmaken van het pv of verslag van vaststelling; een ander oordeel later gaat als aanvullende inlichting in een navolgend stuk; een wijziging in het VHP alleen voor echte vergissingen (A2, A19). |
| 09/12/2026 | Nalezen en ondertekenen per soort bestuursdocument, zoals de tabel in de use cases (A8). |
| 09/12/2026 | Ook externe entiteiten krijgen de kennisgeving via het VHP (A9). |
| 09/12/2026 | De HHM kan een handhavingsdossier manueel sluiten, met een verplichte reden (A3). |
| 09/12/2026 | De tabel *Afspraken* in de [use cases](use-cases.md): één gebruikersdoel per use case, aansluiting via toestanden, scope van aanleiding tot het afsluiten van het handhavingsdossier, voorrangsregel, context, systemen en actoren. |
| 10/12/2026 | Een overdracht van een maatregelendossier ontvangen, aanvaarden of weigeren en de beslissing bekrachtigen wordt een use case (UC29); zelf overdragen is een variant (A14). |
| 10/12/2026 | Beslissingen en stukken van anderen (dagvaarding, gerechtelijke beslissing, beroep van een derde, beroepsbeslissing, akte van art. 85, §4) registreren we in één generieke use case: nakijken of ze al in het VHP staan, anders opladen (UC30). |
| 10/12/2026 | Uitvoering afdwingen: de titel uitvoerbaar waarmerken (en waar nodig een dwangbevel opmaken) en bezorgen aan de gerechtsdeurwaarder binnen de scope (UC26); de ambtshalve uitvoering en de invordering zelf erbuiten; de betaling opvolgen: A15. |
| 10/12/2026 | Hoorzitting en verweer zijn eigen stappen in het hersteldossier, het advies van de Vlaamse Herstelraad een stuk bij de publieke schade (UC19, UC18). Beroep: eerst de vervolgstap *beroep aangetekend*, daarna de beroepsbeslissing (UC26, UC30). |
| 11/12/2026 | Eén manier om een controle te starten, voor elke soort (UC05 *controle starten*); de soort ligt vast bij het plannen. Informatie opvragen en stukken of zelfcontrole nakijken is een stap binnen de controle, bij elke soort (UC06). |
| 11/12/2026 | Voorbereiding, terreinbezoek en verwerking op kantoor zijn één controle. Het terreinbezoek is een deel van de terreincontrole, met een eigen begin (UC05) en einde (UC10); een terreincontrole heeft een of meer terreinbezoeken, een administratieve controle geen (B19). |
| 11/12/2026 | De soorten controle zijn *terreincontrole* en *administratieve controle*; *nakijken zelfcontrole* is geen soort, maar een manier van werken binnen een controle (B20). |
| 14/12/2026 | Uitvoerbaar waarmerken gebeurt meteen na het opladen van een schriftelijke beveiligings- of herstelbeslissing (ook de schriftelijke neerslag van een mondelinge en een herstelschikking): een tweede ondertekening van het document dat het VHP aanmaakt. Alleen het gewaarmerkte stuk gaat naar de adressanten, en die kennisgeving is de betekening (Kaderdecreet, art. 70, §2–§4): termijnen en dwangsom lopen vanaf de dag erna. Niet uitgevoerd: de titel naar de gerechtsdeurwaarder (UC21, UC22, UC23, UC24, UC26). Afgewezen: pas waarmerken als de beslissing niet uitgevoerd wordt, want tot dan kan geen dwangsom verbeurd worden. |
| 14/12/2026 | Verzendoptie per soort stuk: de uitvoerbaar gewaarmerkte beslissing aangetekend met ontvangstbevestiging; de bekrachtigingsbeslissing en de waarschuwing aangetekend; afschriften, controleverslagen, raadgevingen en stukken aan overheden niet aangetekend. Waar een beveiligde zending verplicht is, kan geen lagere optie gekozen worden. Papieren verzending garanderen staat standaard uit (UC23). |
| 14/12/2026 | Rollen en ontvangers per soort stuk, met verplichte ontvangers die niet uitgevinkt kunnen worden en voorgestelde die wel; de herstelinstantie krijgt een rol op het feit als die niet wijzelf zijn (UC22, UC23; A10). |
| 14/12/2026 | Datum van kennisgeving per manier van verzenden, zo dat een termijn nooit te vroeg begint: bij een aangetekende brief de derde werkdag na de afgifte, met ontvangstbevestiging de latere van die dag en de datum op het ontvangstbewijs, via eBox voorlopig ook de derde werkdag (UC24; C11). |
| 14/12/2026 | Ondertekenen gebeurt via Digitaal Ondertekenen (de opvolger van de Digitale Handtekenmap). De HHM tekent als lid van een ondertekengroep van de dienst, zodat afwezigheid niets tegenhoudt; toezichthouders tekenen persoonlijk; *gedelegeerd ondertekenen* wordt niet gebruikt. Een noodprocedure (downloaden, buiten de applicatie gekwalificeerd ondertekenen, opladen) is altijd beschikbaar; de applicatie controleert alleen of de handtekening geldig en gekwalificeerd is en de inhoud ongewijzigd (UC20, UC21; releaseplan, V12). |
| 23/12/2026 | *Verslag van monsterneming*: ondertekenen hoort niet in de definitie; de afbakening zegt wie tekent. Naast de toezichthouders en een opgeroepen getuige of andere toezichthouder (Omgevingshandhavingsbesluit, bijlage 2, art. 14) kan een aanwezige op de exploitatie meetekenen, als getuige of als gewone aanwezige. Een weigering wordt in het verslag vermeld en maakt het niet onbruikbaar. Per handtekening leggen we de naam en *getekend als* vast, niet *hoedanigheid*, want dat begrip hoort bij de belanghebbende (UC08). |
