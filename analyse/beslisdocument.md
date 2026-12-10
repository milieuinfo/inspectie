# Beslisdocument

## 0. Doel en werkwijze

Dit document is **de enige plaats voor open vragen en te nemen beslissingen** in dit project. De
werkdocumenten ([begrippenvoorstel](thesaurus-voorstel.md), [afstemming met het VHP](vhp-afstemming.md),
[use cases](use-cases.md), [regelgevend kader](regelgevend-kader.md)) en de use cases in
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

Na een beslissing: het punt gaat met datum naar deel E, de thesaurus, de werkdocumenten en de use
cases worden aangepast, en de afgewezen alternatieven blijven hier staan.

Dit document vervangt de vragenlijsten in het begrippenvoorstel (§5, §6), de afstemming met het VHP
(§5), de use cases (*Naar het beslisdocument* en de *Open vragen* per use case) en de review van de
thesaurus van 07/12/2026.

**Voorrang bij tegenstrijdigheid** (use cases, *Afspraken*): regelgeving > API van het VHP > beslissingen
hieronder > userflows.

## 1. Overzicht

| Punt | Onderwerp | Status | Voor wie |
|---|---|---|---|
| A1 | Begin van een handhavingsdossier; dreigende schending en raadgeving | voorstel | business |
| A2 | Voortdurende inbreuk en correcties | voorstel | business |
| A3 | Afsluiten van een handhavingsdossier | voorstel | business |
| A4 | Stamdossier: waaraan hangt het? | voorstel | business |
| A5 | Hoedanigheid en de klager | voorstel | business |
| A6 | Handhavingsverzoek als aanleiding | voorstel | business |
| A7 | Controleverslag: opmaken, opladen, GPBV-verslag | voorstel | business |
| A8 | Ondertekening per soort bestuursdocument | voorstel | business |
| A9 | Kennisgeving aan externe entiteiten via het VHP | voorstel | business |
| A10 | Ontvangers en privacy | voorstel | business |
| A11 | Planning en wettelijke termijnen | voorstel | business |
| A12 | Beveiliging door de toezichthouder | voorstel | business |
| B1–B14 | Praktische vragen uit de use cases | 5 met voorstel, 9 open | business |
| C1–C4 | Vragen aan het VHP | open | VHP |
| D1–D8 | Thesaurus en model | voorstel | analyse (wijzelf) |
| E | Beslist | — | — |

---

## 2. Deel A: afbakening en werkprocessen (business)

### A1. Begin van een handhavingsdossier; dreigende schending en raadgeving

- **Vraag.** Met welk stuk begint een handhavingsdossier, en wat gebeurt er met een dreigende
  schending?
- **Voorstel.**
  - Een handhavingsdossier begint met **het eerste bestuursdocument over nieuwe feiten**: een
    waarschuwing, een aanvankelijk pv of een aanvankelijk verslag van vaststelling (UC15, UC16). Een pv
    na een genegeerde waarschuwing komt in hetzelfde dossier.
  - Een **dreigende schending** blijft een oordeel bij een vaststelling (UC09), maar is **geen
    vastgesteld feit voor het VHP**. Ze komt in het controleverslag, eventueel met een schriftelijke
    raadgeving.
  - Een **schriftelijke raadgeving** gaat als los stuk naar het VHP (art. 4, §1, 1°), zonder
    handhavingsdossier, zoals het controleverslag (UC14).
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
- **Gevolg.** Wijzigt de beslissingen van 02/12 en 03/12/2026 (E, VHP-vragen 1 en 2). In de
  thesaurus vervalt de `skos:broadMatch` van *dreigende schending*; *raadgeving*, *waarschuwing* en
  *aanmaning* worden begrippen (D1). De aanmaning is een beslissing van de herstelinstantie (art. 49),
  niet van de toezichthouder: de definitie van *bestuursdocument* wordt daarop aangepast.
- **Bron.** Use cases, *Naar het beslisdocument* 1; UC14; review 07/12/2026, A1.
- **Status:** voorstel.

### A2. Voortdurende inbreuk en correcties

- **Vraag.** Is een inbreuk die bij een volgende controle nog steeds bestaat (bv. exploiteren zonder
  vergunning) een nieuw feit met een nieuw dossier, of de opvolging van het oude?
- **Voorstel.**
  - Zolang het dossier over dat feit open is, is een voortdurende inbreuk **geen nieuw feit**: ze
    gaat met een navolgend pv of verslag naar het bestaande dossier. Pas na het afsluiten van dat
    dossier opent een nieuwe vaststelling een nieuw dossier.
  - Vóór het aanmaken van een dossier zoekt de applicatie in het VHP (`handhavingsdossiers/zoeken`)
    of er al een dossier over dezelfde feiten bestaat, bv. van de politie.
  - Een fout in een doorgegeven feit wordt verbeterd door het feit te verwijderen en opnieuw aan te
    maken; de applicatie bewaart de oude VHP-id in de historiek.
- **Waarom.** De API laat niet toe een feit naar een ander dossier te verplaatsen
  (`PutVastgesteldFeitDto` heeft geen `handhavingsdossierId`), en een dossier kan niet verwijderd,
  samengevoegd of gesplitst worden. Kiezen toezichthouders hier verschillend, dan lopen tellingen en
  recidive uiteen en ontstaat een tweede maatregelendossier voor dezelfde publieke schade.
- **Afgewezen alternatief.** *Elke vaststelling een nieuw feit*: eenvoudig, maar dan krijgt één
  inbreuk evenveel dossiers als controles.
- **Gevolg.** Verfijnt de beslissing van 03/12/2026 (E, VHP-vraag 1): "nieuwe feiten openen altijd
  een nieuw dossier" geldt niet voor een feit dat nog loopt. UC16 en UC09 krijgen een stap
  *bestaand dossier zoeken*.
- **Bron.** Review 07/12/2026, A4.
- **Status:** voorstel.

### A3. Afsluiten van een handhavingsdossier

- **Vraag.** Wanneer is een vastgesteld feit afgehandeld, en wie sluit het dossier?
- **Voorstel.**
  - Per vastgesteld feit **twee sporen**, elk met een eigen afsluiting:
    - *sanctie*: een beslissing over het feit, of verval na 5 jaar (misdrijf) of 3 jaar (inbreuk)
      (Kaderdecreet, art. 35);
    - *herstel*: een attest van uitvoering, de vaststelling dat er geen publieke schade is, of
      verjaring (art. 50).
  - Een feit is afgehandeld als beide sporen afgesloten zijn. Een sepot sluit alleen het spoor
    *sanctie*.
  - Als alle feiten afgehandeld zijn, **stelt de applicatie voor** het dossier te sluiten; de HHM
    bevestigt in de werkvoorraad (UC94). De HHM kan ook manueel sluiten, met een verplichte reden,
    omdat beslissingen van het parket nog niet in het VHP staan.
  - Een gesloten dossier gaat niet meer open; nieuwe feiten openen een nieuw dossier.
- **Waarom.** T25 (use cases) noemt "herstel nagegaan, definitieve beslissing of sepot": een sepot
  over de sanctie zegt niets over het herstel, en zonder beslissing van het parket sluit een dossier
  nooit. Het VHP kent geen status of einddatum voor een dossier: afsluiten bestaat alleen bij ons.
  Omdat de HHM bevestigt, hoeft een automatische afsluiting nooit teruggedraaid te worden (vraag bij
  UC28).
- **Afgewezen alternatief.** *Volledig automatisch sluiten*: een vergissing van het systeem is dan
  niet te herstellen, want een gesloten dossier gaat niet meer open.
- **Gevolg.** UC28 en T25 aanpassen; UC24 bewaakt de verval- en verjaringstermijnen (A11).
- **Bron.** Use cases, *Naar het beslisdocument* 3; UC28; review 07/12/2026, A4.
- **Status:** voorstel.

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
- **Gevolg.** Definitie van *stamdossier* in de thesaurus; of het een eigen klasse wordt of een
  `dossier:Dossier`, is een modelkeuze (D8).
- **Bron.** Review 07/12/2026, A2; UC01.
- **Status:** voorstel.

### A5. Hoedanigheid en de klager

- **Vraag.** Hoe houden we de VHP-rol en de hoedanigheid van een belanghebbende uit elkaar, en wat
  gebeurt er met de identiteit van een klager?
- **Voorstel.**
  - Twee aparte lijsten: de **VHP-rol** (vermoedelijke overtreder, parket, andere belanghebbende, …)
    en de **hoedanigheid** (eigenaar, architect, bedrijfsleider, exploitant, vergunninghouder, …).
    Een belanghebbende krijgt per feit één VHP-rol en nul of meer hoedanigheden.
  - Alle hoedanigheden worden als rol gedefinieerd ("rol van een belanghebbende die …"), niet als
    persoon.
  - De **klager** blijft in de applicatie (bij de aanleiding) en gaat niet als belanghebbende naar
    het VHP, tenzij hij zelf bij een feit betrokken is.
- **Waarom.** Nu staan eigenaar, klager en de andere *onder* de VHP-rol *andere belanghebbende*: een
  eigenaar die zelf vermoedelijk overtreder is, verliest dan zijn hoedanigheid. Een klager als andere
  belanghebbende zou zijn identiteit in het VHP zetten, zichtbaar voor alle partijen.
- **Gevolg.** Verfijnt de beslissing van 03/12/2026 over hoedanigheden (E). Definities in de
  thesaurus aanpassen (D6).
- **Bron.** Review 07/12/2026, A3.
- **Status:** voorstel.

### A6. Handhavingsverzoek als aanleiding

- **Vraag.** Hoe registreren we een handhavingsverzoek?
- **Voorstel.** *Handhavingsverzoek* wordt een soort aanleiding, naast *volgens planning*, *klacht*,
  *melding* en *incident*, met de wettelijke definitie (Kaderdecreet, art. 96). Bij het registreren
  start een termijn van 60 dagen voor de beslissing (Omgevingshandhavingsbesluit, art. 13), die UC24
  bewaakt.
- **Waarom.** Een handhavingsverzoek heeft eigen voorwaarden voor ontvankelijkheid, een
  beslistermijn, een eigen beslissing in het VHP en een plaats in het maatregelenregister. Als klacht
  geregistreerd wordt de termijn niet opgevolgd.
- **Gevolg.** Nieuw begrip in de thesaurus; UC01 en UC24 aanvullen. De andere punten over de
  aanleiding uit de review zijn verwerkt op 08/12/2026 (soort, meerdere aanleidingen per controle,
  *geplande controle* geschrapt).
- **Bron.** Review 07/12/2026, B4.
- **Status:** voorstel.

### A7. Controleverslag: opmaken, opladen, GPBV-verslag

- **Vraag.** Wanneer wordt een controleverslag opgemaakt en opgeladen, en wie beslist dat?
- **Voorstel.**
  - Opmaken en opladen zijn **optioneel**; de toezichthouder (TH1) beslist. Een opgeladen
    controleverslag is een los stuk, zonder handhavingsdossier.
  - Uitzondering: na **elk bezoek aan een GPBV-installatie** is een verslag verplicht, ook als er een
    pv volgt, binnen 60 dagen aan de exploitant en binnen 4 maanden openbaar
    (Omgevingshandhavingsbesluit, bijlage 5, art. 7). De applicatie maakt daarvoor een taak met
    termijn.
- **Waarom.** Art. 9, §2 maakt het controleverslag optioneel; art. 4, §1, 2° noemt het bij de
  documenten van het digitaal klassement. De beslissing van 02/12/2026 en de userflow lieten het
  buiten het VHP.
- **Gevolg.** Wijzigt de beslissing van 02/12/2026 (E, VHP-vraag 2: naleving alleen in het
  controleverslag, dat niet werd doorgegeven). UC13 aanpassen.
- **Bron.** Use cases, *Naar het beslisdocument* 2; UC13; review 07/12/2026, B7.
- **Status:** voorstel.

### A8. Ondertekening per soort bestuursdocument

- **Voorstel.** Zoals de tabel *Bestuursdocumenten: wie leest na, wie ondertekent, wat gaat naar het
  VHP* in de [use cases](use-cases.md): controleverslag en schriftelijke raadgeving zonder nalezing,
  getekend door TH1 (of TH2); alle andere soorten nagelezen door de HHM en getekend door TH1 (of TH2)
  en daarna de HHM. Elk bestuursdocument wordt gekwalificeerd elektronisch ondertekend (Kaderdecreet,
  art. 4, §1).
- **Bron.** Use cases, *Naar het beslisdocument* 4; UC20, UC21.
- **Status:** voorstel.

### A9. Kennisgeving aan externe entiteiten via het VHP

- **Voorstel.** Ook externe entiteiten (andere overheidsdiensten) krijgen de kennisgeving via het VHP.
  Elke ontvanger staat daarvoor als belanghebbende in het VHP (een overheidsdienst met OVO-code), maar
  wordt niet aan het vastgesteld feit gekoppeld.
- **Waarom.** De userflow zei dat het VHP niet naar externe entiteiten verstuurt; de API laat het wel
  toe voor wie als belanghebbende geregistreerd is. Eén kanaal voor alle kennisgevingen houdt de
  opvolging per ontvanger (Kaderdecreet, art. 7) op één plaats.
- **Bron.** Use cases, *Naar het beslisdocument* 5; UC23.
- **Status:** voorstel.

### A10. Ontvangers en privacy

- **Voorstel.** Een belanghebbende ontvangt een stuk alleen als hij betrokken is bij minstens één
  vastgesteld feit in dat stuk. Bij ketentoezicht kan één controle zo meerdere pv's en
  handhavingsdossiers opleveren.
- **Bron.** Use cases, *Naar het beslisdocument* 6; UC16, UC23.
- **Status:** voorstel.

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
    | mondelinge beveiligingsbeslissing: binnen 5 werkdagen schriftelijk, vervalt na 14 dagen zonder bekrachtiging | Kaderdecreet, art. 67 |
    | verval sanctie: 5 jaar (misdrijf), 3 jaar (inbreuk) | Kaderdecreet, art. 35 |
    | verjaring herstel | Kaderdecreet, art. 50 |
    | beslissing op een handhavingsverzoek: 60 dagen | Omgevingshandhavingsbesluit, art. 13 |

- **Bron.** Review 07/12/2026, B7.
- **Status:** voorstel.

### A12. Beveiliging door de toezichthouder

- **Vraag.** Welke beveiligingsbeslissingen neemt de toezichthouder zelf, en hoe volgt de applicatie
  ze op?
- **Voorstel.**
  - *Bestuursdwang* is ook een vorm van de beveiligingsbeslissing, naast het *bestuurlijk
    beveiligingsbevel* (Kaderdecreet, art. 65, §1 en §3); in die vorm mag de toezichthouder ze zelf
    toepassen (§2). Het VHP vraagt daarvoor de verplichte boolean `bestuursdwang`.
  - Een mondelinge beslissing wordt binnen 5 werkdagen schriftelijk bevestigd en vervalt na 14 dagen
    zonder **bekrachtiging** (art. 67): beide worden termijnen in UC24 (A11).
  - Het *stakingsbevel* (VCRO, oude dossiers) heeft als opvolger het bestuurlijk beveiligingsbevel.
- **Open.** DABM art. 16.1.4 laat een beveiligingsmaatregel toe bij een aanzienlijk risico "ongeacht
  of er een misdrijf, inbreuk of een normschending bestaat of dreigt". Dat past niet in de keten
  *vastgesteld feit → maatregelendossier* van het VHP. Voorstel: voorlopig buiten scope, tot het VHP
  zegt hoe zo'n beslissing geregistreerd wordt (C4).
- **Gevolg.** Begrippen *bestuurlijk beveiligingsbevel* en *bekrachtiging* in de thesaurus; UC18
  aanvullen.
- **Bron.** Review 07/12/2026, B1.
- **Status:** voorstel.

---

## 3. Deel B: praktische vragen uit de use cases (business)

| Punt | Use case | Vraag | Voorstel | Status |
|---|---|---|---|---|
| B1 | UC01 | Welke soorten aanleiding zijn er, en komen klachten ook binnen via een extern meldpunt dat we moeten koppelen? | Soorten: volgens planning, klacht, melding, incident, handhavingsverzoek (A6). Meldpunt: open. | voorstel / open |
| B2 | UC02 | Moet de applicatie een agenda of de beschikbaarheid van toezichthouders tonen? | Nee: de geplande dag volstaat. | voorstel |
| B3 | UC03 | Wordt meetapparatuur in DBS of in TOBE gereserveerd? | — | open |
| B4 | UC04, UC08 | Wordt het monsternameverslag in DBS of in TOBE gemaakt en ondertekend, en hoe? | In DBS, op het toestel, omdat de belanghebbende op het terrein meetekent. Het monsternameverslag is geen bestuursdocument van het VHP, dus art. 4 (gekwalificeerde handtekening) geldt er niet voor; een eenvoudige elektronische handtekening volstaat. | voorstel |
| B5 | UC04 | Na hoeveel dagen volgt de applicatie een ontbrekend analyseverslag op, en hangt dat af van het inspectietype? | Een instelbare termijn per inspectietype; de waarde geeft de business. | voorstel / open |
| B6 | UC06 | Hoe komen zelfcontroledata binnen (upload, koppeling met een ander systeem)? | — | open |
| B7 | UC07 | Wie beheert de inspectieformulieren en de codes van het Omgevingshandhavingsplan (OHP)? | — | open |
| B8 | UC11 | Gebeurt de toetsing aan de norm in TOBE of in DBS? | — | open |
| B9 | UC15 | Hoe is het waarschuwingsnummer opgebouwd ("waarschuwings-nr. na datum (controle)")? | — | open |
| B10 | UC16 | Genereert de applicatie het pv-nummer zelf volgens de opbouw van het parket, of vraagt ze het aan? | — | open |
| B11 | UC18 | Welke beslissingen over publieke schade neemt de inspectie zelf, en welke (dagvaarding, publieke herstelvordering) gaan via een andere dienst? | — | open |
| B12 | UC24 | Hoeveel dagen vooraf verschijnt een naderende termijn in de werkvoorraad? | Instelbaar; de standaardwaarde geeft de business. | voorstel / open |
| B13 | UC25 | Langs welk kanaal komen meldingen van uitvoering binnen (mail, e-loket)? | — | open |
| B14 | UC94 | Welke indicatoren wil de HHM op teamniveau zien (aantal open dossiers, gemiddelde doorlooptijd, …)? | — | open |

De vragen bij UC13 (wie beslist over het opladen van een controleverslag), UC14 (raadgeving en
dossier) en UC28 (een automatisch gesloten dossier terugdraaien) zijn opgenomen in A7, A1 en A3.

---

## 4. Deel C: vragen aan het VHP

| Punt | Vraag | Waarom |
|---|---|---|
| C1 | Mag `vastgesteldFeitIds` van een maatregelendossier feiten uit meerdere handhavingsdossiers bevatten? | Publieke schade door een voortdurende inbreuk (A2). |
| C2 | Welk basisregister hoort bij `perceel.objectId` in `PostLocatieDto`? | Locaties volgen de registratie in het VHP (E, VHP-vraag 8). |
| C3 | In welk coördinatenstelsel staan de coördinaten van een `PointDto`? | Idem. |
| C4 | Hoe wordt een beveiligingsmaatregel zonder vastgesteld feit (DABM, art. 16.1.4) geregistreerd? | A12. |

Status: open.

---

## 5. Deel D: thesaurus en model (analyse)

Deze punten beslissen we zelf; ze staan hier zodat ze niet verloren gaan. Ze worden verwerkt vóór de
eerste datavoorbeelden (D1–D3, D8) of bij de volgende ronde in de thesaurus (D4–D7).

- **D1. Beslissing en document.** Regel: *de beslissing is de handeling, het bestuursdocument is de
  neerslag ervan*. Nu heeft *bestuurlijke herstelbeslissing* een `closeMatch` naar een documenttype,
  en *bestuurlijke beveiligingsbeslissing* een `exactMatch` naar een beslissingstype. Nieuwe begrippen,
  elk met een `exactMatch` naar het VHP-type: *stuk*, *proces-verbaal*, *verslag van vaststelling*,
  *controleverslag*, *administratief verslag*, *raadgeving*, *waarschuwing*, *aanmaning* (A1). Elk heeft
  eigen regels (Kaderdecreet, art. 9, §2–§5), dus wellicht klassen (R18). De *hoedanigheid van agent of
  officier van gerechtelijke politie* (art. 8) wordt een apart begrip, los van de hoedanigheid in de
  VHP-betekenis.
- **D2. SKOS-mappings.** `closeMatch` en `exactMatch` alleen tussen begrippen van dezelfde soort;
  `skos:relatedMatch` tussen een instantie en een rol, of een beslissing en een documenttype. Het
  sjabloon in de kop van de TTL aanpassen.
- **D3. Vastgesteld feit.** Definitie zonder "oordeel" (de bewijskracht van het pv geldt "voor de
  feitelijke vaststellingen", art. 9, §4): "gedraging of toestand die een toezichthouder heeft
  vastgesteld en als misdrijf, inbreuk of normschending kwalificeert". *Soort vastgesteld feit* wordt
  één codelijst; nu staan de soorten deels onder *vastgesteld feit*, deels onder *gedraging*.
  *Vaststelling* scheiden in de handeling (waarnemen) en het vastgelegde resultaat.
- **D4. Controle en zelfcontrole.** *Zelfcontrole* heeft twee betekenissen: de metingen van de
  exploitant (het begrip) en het nakijken ervan door de toezichthouder (een soort controle in het
  domeinmodel, zonder begrip). *Zelfcontrole* heeft geen `broader` en geen `topConceptOf`. Voorstel
  voor de datavoorbeelden: één controle per exploitatie, met een of meer aanleidingen en
  inspectietypes.
- **D5. Afwijkingen tegenover het VHP.** Een hersteldossier heeft in het VHP precies één
  `adressantId`: bij meerdere overtreders meerdere hersteldossiers (in de scopeNote). Het begrip
  *adressant* ontbreekt. Het VHP vraagt bij een rechtsbrononderdeel een Codex-document en
  -artikel: een bijzondere vergunningsvoorwaarde of een RUP-voorschrift heeft er geen; een tabel van
  ELI naar Codex-artikel aanleggen en beslissen naar welke bepaling die verwijzen.
- **D6. Definities.**
  - *Overtreder*: "betrokken bij" dekt ook de klager; liever art. 27, §1: wie het feit "uitgevoerd, er
    opdracht toe gegeven of er medewerking aan verleend" heeft.
  - *Handhavingsbeslissing*: de onmiddellijke inning is een beslissing van de toezichthouder
    (art. 87); *sepot* is dubbelzinnig (parket of bestuurlijk sepot).
  - *Handhavingsdossier*: de procesregels in de scopeNote zijn modelregels en horen hier (A1–A3).
  - *Hoedanigheid* en de engere begrippen als rol (A5); *stamdossier* (A4).
  - *GPBV-installatie* `broader` *installatie*: indeling tussen definities uit twee bronnen.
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
  - *Attest van doorhaling* (art. 85, §3) ontbreekt naast het attest van uitvoering.
  - DABM art. 16.1.1: de lokale kopie geldt tot 02/12/2026; opnieuw ophalen.
  - Vorm: definities nu eens met, dan zonder lidwoord; altLabels die alleen een meervoud zijn;
    `narrower` bij slechts enkele hiërarchieën.
- **D8. Stamdossier in het model.** Een eigen klasse, of een `dossier:Dossier`? Een
  `dossier:Dossier` (OSLO Dossier) groepeert stukken; het stamdossier groepeert activiteiten en
  andere dossiers. Te beslissen in fase 2 (ontologie), na A4.

Verwerkt uit de review van 07/12/2026 (08/12/2026): Seveso-indeling als breder begrip van hoge- en
lagedrempelinrichting; geschrapte VCRO-bouwtermen en *aannemer*.

---

## 6. Deel E: beslist

Kort, met de datum. De volledige afweging staat in de git-geschiedenis van het
[begrippenvoorstel](thesaurus-voorstel.md) en de [afstemming met het VHP](vhp-afstemming.md).

### Begrippen en definities

| Datum | Beslissing |
|---|---|
| 02/12/2026 | *Vaststelling* en *vastgesteld feit* zijn geen synoniemen: een vaststelling is wat een toezichthouder waarneemt, een vastgesteld feit het oordeel daarover dat naar het VHP gaat (zie D3). |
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
| 03/12/2026 | *Hoedanigheid*: de rollen van het VHP plus een vaste lijst die *andere belanghebbende* verfijnt (zie A5). |
| 03/12/2026 | *Risicoklasse* is een eigen inschatting per exploitatie, los van klasse 1/2/3 (zie A11). |
| 04/12/2026 | Opvragen van informatie bij externen is een stap binnen een controle, geen reden van een aanleiding. |
| 08/12/2026 | Aanleiding: soort (volgens planning, klacht, melding, incident), meerdere aanleidingen per controle; *geplande controle* geschrapt. |

### Afstemming met het VHP

| Datum | Beslissing |
|---|---|
| 02/12/2026 | *Belanghebbende* in de VHP-betekenis; de rollen bij een vergunning worden hoedanigheden. |
| 03/12/2026 | Eén handhavingsdossier per aanvankelijk pv of verslag van vaststelling, met zijn navolgende stukken (zie A1 en A2). Aanleiding, taak, controle en controleverslag hangen aan het stamdossier. Nul, één of meer maatregelendossiers per handhavingsdossier, bij publieke schade. |
| 03/12/2026 | *Aanvankelijk / navolgend* is een eigenschap van het pv en het verslag van vaststelling (`TypePvEnum`). Nieuwe feiten altijd in een aanvankelijk stuk. |
| 03/12/2026 | Geen actiepunt *is* een vervolgstap. Het afsluiten van een actiepunt levert een vervolgstap op als het volgt uit een bestuursdocument dat in het VHP een beslissing is (zie de tabel hieronder). Actiepunten uit een raadgeving, een controleverslag of een interne opvolging blijven intern. |
| 03/12/2026 | Locaties volgen de registratie in het VHP en de verplichte velden van `PostLocatieDto`; een punt of begrenzing alleen als niet-gespecificeerde locatie. |
| 03/12/2026 | Oude VCRO-dossiers (stakingsbevel, last onder dwangsom, minnelijke schikking van vóór 1/4/2026) vallen buiten scope: de applicatie maakt alleen nieuwe dossiers en geeft geen oude door. |
| 03/12/2026 | De historiek per perceel komt uit de recidive-module van het VHP. Het gemeentelijk vergunningenregister is de verantwoordelijkheid van de gemeenten; de applicatie geeft niets rechtstreeks door. |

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
| 09/12/2026 | De tabel *Afspraken* in de [use cases](use-cases.md): één gebruikersdoel per use case, aansluiting via toestanden, scope van aanleiding tot het afsluiten van het handhavingsdossier, voorrangsregel, context, systemen en actoren. |
