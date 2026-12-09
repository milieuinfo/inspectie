# Review van de thesaurus (07/12/2026)

Stand: `inspectie_thesaurus.ttl` op `main` (commit 817b88d), 123 begrippen. Vier reviews liepen
parallel, elk vanuit een eigen invalshoek: regelgeving, koppeling met het VHP, conceptuele
samenhang en werkprocessen. Hieronder zijn hun bevindingen samengevoegd. Bevindingen die in meer
reviews terugkwamen, staan één keer. De kernbeweringen zijn nagekeken in de lokale wetteksten
(`analyse/bronnen/regelgeving/`), de VHP-API (`analyse/bronnen/vhp/dossier-module.yaml`) en de TTL.
Regelnummers verwijzen naar de TTL.

**Wat in orde is.** Alle definities uit art. 2 van het Kaderdecreet, uit DABM art. 5.1.1 en 16.1.2,
uit de VCRO en uit het Omgevingshandhavingsbesluit (bijlage 5) staan er letterlijk en met het
juiste artikelnummer. Elk begrip heeft een definitie en een bron. Elke VHP-IRI bestaat in
`vhp.ttl`. Er zijn geen cycli in `skos:broader`, en geen enkele `broader` wijst naar een ander
schema. De identificatie van belanghebbenden (INSZ, KBO, OVO-code) sluit aan op het VHP.

**Ernst.** *Blokkerend*: moet beslist zijn voor de eerste datavoorbeelden, anders ligt het vast in
model, schema en koppeling. *Belangrijk*: vóór de ontologie. *Klein*: bij de volgende ronde.

Elk nieuw begrip dat hieronder wordt voorgesteld, staat als term in de wet of in een
VHP-codelijst. Maar geen enkel ervan wordt gedefinieerd in art. 2. De definitie is dus telkens
afgeleid, en de scopeNote moet dat vermelden.

---

## A. Blokkerend

### A1. Waar begint een handhavingsdossier? De waarschuwing en de dreigende schending passen niet

*Gevonden door alle vier de reviews.*

- **Wat de wet zegt.** De toezichthouder kan een **raadgeving** geven (Kaderdecreet, art. 10, §1)
  of een **waarschuwing** (art. 10, §2). Over de waarschuwing zegt de wet: "In dat geval wordt
  alleen een proces-verbaal of verslag van vaststelling opgesteld […] als de termijn tot
  regularisatie […] wordt genegeerd." De **aanmaning** is een instrument van de herstelinstantie
  (art. 49), niet van de toezichthouder.
- **Het probleem.**
  - De afbakening luidt "één handhavingsdossier per aanvankelijk pv of verslag van vaststelling"
    (r. 185). Een schending die met een waarschuwing wordt afgehandeld, heeft dan geen dossier.
  - In het VHP vraagt elk vastgesteld feit een `handhavingsdossierId` (`PostVastgesteldFeitDto`,
    verplicht).
  - De **dreigende schending** gaat naar het VHP als `CONTROLE_GEEN_SCHENDING` (r. 969,
    `skos:broadMatch`). Daarvoor is dus een dossier nodig. Tegelijk zegt r. 185 dat "een
    controle zonder schending geen handhavingsdossier krijgt".
  - Bovendien betekent `CONTROLE_GEEN_SCHENDING` letterlijk *naleving*, en naleving sturen we
    juist niet door. Wat we uit het VHP terugkrijgen, is daardoor dubbelzinnig: het kan naleving
    of een dreiging zijn.
- **Ontbrekende begrippen.** Raadgeving, waarschuwing en aanmaning staan niet in de thesaurus.
  Het VHP kent wel de types `WAARSCHUWING` en `SCHRIFTELIJKE_RAADGEVING`. De definitie van
  *bestuursdocument* schrijft de aanmaning toe aan de toezichthouder; dat klopt niet met art. 49.
- **Voorstel.**
  - Het handhavingsdossier begint met **het eerste stuk over nieuwe feiten**: een waarschuwing,
    een aanvankelijk pv of een verslag van vaststelling.
  - De dreigende schending is geen soort vastgesteld feit meer. Ze wordt een bevinding in het
    controleverslag, met een raadgeving (art. 9, §2, vierde lid; art. 10, §1), en wordt niet
    doorgegeven.
  - De `broadMatch` op r. 969 vervalt.
  - Nieuwe begrippen *raadgeving*, *waarschuwing* en *aanmaning*, elk met een `exactMatch` naar
    het VHP-type.

### A2. Stamdossier: aan de exploitant gekoppeld, terwijl de rest aan de exploitatie hangt

*Gevonden in de reviews conceptuele samenhang en werkprocessen.*

- **Het probleem.** Het stamdossier "bundelt de gegevens over één exploitant" (r. 876). Maar
  risicoklasse, controle en vergunning hangen aan de exploitatie. De planning volgens de wet
  gebeurt per installatie of inrichting (bijlage 5, art. 4; samenwerkingsakkoord Seveso, art. 2,
  1°).
- **Scenario's die misgaan.**
  - *Overname*: de exploitant verandert. De opvolging van jaren (controles, open dossiers)
    blijft dan bij de vorige exploitant.
  - *Groep met tien vestigingen*: één stamdossier, waarin alles door elkaar staat.
  - *Geurklacht zonder gekende bron*: er is geen stamdossier om de klacht aan te hangen.
  - *Toezicht op een erkend laboratorium of een asbestdeskundige*: dat is geen exploitant.
- **Conceptueel.** Het stamdossier groepeert activiteiten en andere dossiers. Een
  `dossier:Dossier` in OSLO Dossier groepeert stukken. Het stamdossier is dus geen dossier in die
  zin.
- **Voorstel.**
  - Het stamdossier per **exploitatie** (of exploitatielocatie). De exploitant is een koppeling
    met een periode, en een overzicht per exploitant wordt afgeleid.
  - Een aanleiding kan bestaan zonder gekende exploitatie.
  - Beslissen of het stamdossier een eigen klasse is of een `dossier:Dossier`.
  - *Exploitatielocatie* als begrip opnemen: de definitie van exploitatie gebruikt de term al.

### A3. Hoedanigheid: rol en persoon door elkaar

*Gevonden in de reviews conceptuele samenhang en VHP.*

- **Het probleem.**
  - Hoedanigheid is gedefinieerd als een rol. De engere begrippen zijn echter als persoon
    gedefinieerd: "natuurlijke persoon of rechtspersoon die …" (r. 973–1065, 1240–1317).
  - Eigenaar, aannemer, klager en de andere staan `broader` *andere belanghebbende*, een
    VHP-rol. Een eigenaar die zelf vermoedelijk overtreder is, verliest daardoor zijn
    hoedanigheid. In het VHP heeft alleen `AndereBelanghebbendeIdDto` een veld `hoedanigheid`.
  - Exploitant en vergunninghouder staan volgens `vhp-afstemming.md` §1 in de lijst, maar in de
    TTL alleen als `related`.
  - In een klassenboom (R18) zou één persoon met twee rollen twee instanties worden.
- **Voorstel.**
  - Twee aparte lijsten: de **VHP-rol** (vermoedelijke overtreder, parket, …) en de
    **hoedanigheid** (eigenaar, aannemer, …).
  - Alle begrippen definiëren als rol ("rol van een belanghebbende die …"). Een belanghebbende
    krijgt per feit één VHP-rol en nul of meer hoedanigheden.
  - Beslissen of exploitant en vergunninghouder waarden zijn van de hoedanigheid, of aparte rollen
    met een periode tegenover exploitatie en vergunning (RIEPR, AP Omgevingsvergunning).
  - **Klager**: als andere belanghebbende komt zijn identiteit in het VHP terecht. Dat vraagt een
    bewuste keuze over anonimiteit en privacy.

### A4. De dossierafbakening houdt geen rekening met wat de VHP-API niet kan

*Gevonden in de reviews VHP en werkprocessen.*

- **Wat de API niet toelaat (geverifieerd in de yaml).**
  - `PutVastgesteldFeitDto` heeft geen `handhavingsdossierId`: een feit kan niet naar een ander
    dossier verhuizen.
  - Een handhavingsdossier kent geen DELETE, samenvoegen of splitsen.
  - De `vastgesteldFeitIds` van een maatregelendossier liggen vast bij het aanmaken.
- **Gevolgen.**
  - **Voortdurende inbreuk** (exploiteren zonder vergunning, vastgesteld bij drie controles):
    is dat telkens een nieuw feit en dus een nieuw dossier, of een navolgend pv? Toezichthouders
    zullen verschillend kiezen. Dan lopen tellingen en recidive uiteen, en ontstaat er een tweede
    maatregelendossier voor dezelfde publieke schade.
  - Een correctie kan alleen door een feit te verwijderen en opnieuw aan te maken. Het feit krijgt
    dan een nieuwe VHP-id.
  - Maakte de politie al een dossier over dezelfde feiten aan, dan leidt onze regel tot een tweede
    dossier (vermoeden).
- **Afsluiten.** "Afgehandeld (herstel nagegaan, definitieve beslissing **of** sepot)" (r. 185)
  sluit te vroeg af: een sepot over de sanctie zegt niets over het herstel. Neemt het parket geen
  beslissing, dan sluit het dossier nooit. Het VHP heeft geen status of einddatum voor dossiers;
  afsluiten bestaat dus alleen bij ons.
- **Voorstel.**
  - Een regel voor de voortdurende inbreuk vastleggen.
  - Per vastgesteld feit twee sporen met elk een eigen afsluiting:
    - *sanctie*: beslissing, of verval na 5 jaar (misdrijf) of 3 jaar (inbreuk), Kaderdecreet,
      art. 35;
    - *herstel*: attest, geen publieke schade, of verjaring, art. 50.
  - Vóór het aanmaken van een dossier eerst `handhavingsdossiers/zoeken` aanroepen.
  - Bij het VHP navragen of `vastgesteldFeitIds` over meerdere handhavingsdossiers heen mag gaan.

---

## B. Belangrijk

### B1. De beveiliging door de toezichthouder is onvolledig (regelgeving)

- **Bestuursdwang** staat alleen onder *bestuurlijke herstelbeslissing* (r. 132). Art. 65, §1
  maakt het ook een vorm van de beveiligingsbeslissing: "in de vorm van bestuursdwang of een
  bestuurlijk beveiligingsbevel". In die vorm mag de toezichthouder ze zelf toepassen (§2).
  Het VHP heeft daarvoor een verplichte boolean `bestuursdwang` bij beveiligingsbeslissingen.
- **Ontbrekende begrippen:**
  - *bestuurlijk beveiligingsbevel* (art. 65, §3);
  - *bekrachtiging* (art. 67, §2: de beslissing vervalt na 14 dagen zonder bekrachtiging);
  - de schriftelijke bevestiging van een mondelinge beslissing binnen 5 werkdagen (art. 67, §1).
- **Beveiligingsmaatregel.** DABM art. 16.1.4 breidt het begrip uit naar een aanzienlijk risico
  "ongeacht of er een misdrijf, inbreuk of een normschending bestaat of dreigt". Dat past niet in
  de VHP-keten *feit → maatregelendossier* (vermoeden).
- **Stakingsbevel.** De vervanger is het bestuurlijk beveiligingsbevel, niet een beslissing
  (r. 735).

### B2. Beslissing, document en maatregel door elkaar

- **Het probleem.**
  - *Bestuurlijke herstelbeslissing* (een rechtshandeling) heeft een `closeMatch` naar een
    **documenttype** (r. 109).
  - *Bestuurlijke beveiligingsbeslissing* heeft een `exactMatch` naar een **beslissingstype**.
  - *Bestuursdocument* somt zowel documenten als beslissingen op.
- **Ontbrekende begrippen.** *Stuk*, *proces-verbaal*, *verslag van vaststelling*,
  *controleverslag* en *administratief verslag* zijn geen begrip. Elk heeft nochtans eigen regels
  (art. 9, §2–§5: wie het krijgt, en welke hoedanigheid de opsteller nodig heeft). Volgens R18
  zijn dat klassen.
- **Voorstel.**
  - De regel: *de beslissing is de handeling, het bestuursdocument is de neerslag ervan*.
  - De vijf begrippen opnemen, met `exactMatch` naar het VHP-type.
  - De *hoedanigheid van agent of officier van gerechtelijke politie* (art. 8) als apart begrip,
    los van de hoedanigheid in de VHP-betekenis.

### B3. SKOS-mappings te ruim gebruikt

- **Het probleem.** `closeMatch` en `exactMatch` worden gebruikt tussen begrippen van een andere
  soort: instantie → rol (r. 89, 214, 365), beslissing → documenttype. Een generator die via
  matches vertaalt, neemt die fout over.
- **Ongelijk gebruik.** *Parket* heeft een `exactMatch` naar zijn rol, de andere instanties een
  `closeMatch`.
- **Voorstel.** `skos:relatedMatch` voor verwante begrippen van een andere soort. Het sjabloon in
  de kop van de TTL daarop aanpassen.

### B4. Aanleiding: drie indelingen door elkaar; het handhavingsverzoek ontbreekt

- **Aanleiding** is gedefinieerd als een *reden*. Daaronder staan:
  - een mededeling met een afzender (klacht, melding);
  - een gebeurtenis (incident);
  - een soort controle (*geplande controle*, die ook `broader` controle is, r. 914).
- **Gevolg.** "Klacht ⊂ aanleiding" legt 1:1 vast. Daardoor passen deze gevallen niet:
  - meerdere klachten over dezelfde hinder;
  - één klacht over twee bedrijven.
- **Handhavingsverzoek** (Kaderdecreet, art. 96). Het heeft eigen voorwaarden voor
  ontvankelijkheid, een beslistermijn van 60 dagen (Omgevingshandhavingsbesluit, art. 13), een
  eigen VHP-beslissing en een plaats in het maatregelenregister. Nu valt het onder *klacht*, en
  dan wordt de termijn niet opgevolgd.
- **Voorstel.**
  - De aanleiding is het object dat toezicht opstart. De *reden* wordt een codelijst.
  - Klacht en melding worden eigen begrippen, `related` met aanleiding.
  - *Handhavingsverzoek* opnemen met de wettelijke definitie.
  - *Geplande controle* weghalen onder controle.

### B5. Controle: soorten en assen

- **Twee assen onder controle.** Reden (gepland) en wijze (administratief of terrein).
- **Zelfcontrole heeft twee betekenissen.** Het begrip zelf: de metingen van de exploitant. Het
  type controle *zelfcontrole* in het domeinmodel: het nakijken daarvan door de toezichthouder.
  Die tweede betekenis heeft geen begrip.
- **Zelfcontrole is een wees.** Het heeft geen `broader` en geen `topConceptOf`.
- **Hoeveel hoort bij één controle?** Eén bezoek kan drie klachten en een routinebezoek dekken.
  Voorstel: één controle per exploitatie, met 1..n aanleidingen en 1..n inspectietypes.

### B6. Vastgesteld feit gedefinieerd als "oordeel"

- **Het probleem.** De bewijskracht van het pv geldt "voor de feitelijke vaststellingen"
  (art. 9, §4), niet voor een oordeel.
- **Soorten verspreid.** De soorten staan op twee plaatsen: dreigende schending is `narrower`
  vastgesteld feit, maar inbreuk, misdrijf en normschending staan onder *gedraging*.
- **Vaststelling** mengt de handeling (waarnemen) met het vastgelegde resultaat.
- **Voorstel.**
  - Vastgesteld feit: "gedraging of toestand die een toezichthouder heeft vastgesteld en als
    misdrijf, inbreuk of normschending kwalificeert".
  - *Soort vastgesteld feit* wordt één codelijst.

### B7. Planning en termijnen zonder begrippen (regelgeving en werkprocessen)

**Planning volgens de wet.**

- *GPBV*: een **controleplan** (bijlage 5, art. 3) en **programma's voor routinematige
  controles** (art. 4).
  - Bezoekfrequentie: om de 1 tot 3 jaar, naargelang het risico.
  - Een bijkomend bezoek binnen 6 maanden na een **ernstige schending**.
- *Seveso*: een **inspectieplan** (samenwerkingsakkoord, art. 33).
- Geen van deze begrippen staat in de thesaurus.
- De **risicoklasse** heeft geen waarden en geen geldigheidsperiode. Achteraf kan je dan niet
  aantonen welke frequentie gold.

**Wettelijke termijnen zonder vastgelegde startdatum.**

| Termijn | Bron |
|---|---|
| verslag binnen 60 dagen aan de exploitant, openbaar binnen 4 maanden | bijlage 5, art. 7 |
| mondelinge beveiligingsbeslissing: binnen 5 werkdagen schriftelijk, vervalt na 14 dagen | Kaderdecreet, art. 67 |
| verval sanctie: 5 jaar (misdrijf), 3 jaar (inbreuk) | Kaderdecreet, art. 35 |
| verjaring herstel | Kaderdecreet, art. 50 |
| beslissing op een handhavingsverzoek: 60 dagen | Omgevingshandhavingsbesluit, art. 13 |

**Verslag na een GPBV-bezoek.** Dat is iets anders dan het controleverslag van art. 9, §2: het is
verplicht na *elk* bezoek, ook als er een pv volgt.

**Voorstel.**
- De wettelijke termen opnemen: controleplan, inspectieplan, programma voor routinematige
  controles, ernstige schending.
- De risicoklasse een waardelijst en een geldigheidsperiode geven.
- Een begrip *wettelijke termijn*: een startgebeurtenis, een duur en een rechtsgrond, waaruit
  taken automatisch worden aangemaakt.

### B8. Andere afwijkingen tegenover het VHP

- **Hersteldossier.** In het VHP heeft een hersteldossier precies één `adressantId`. Bij meerdere
  overtreders zijn er dus meerdere hersteldossiers. Dat in de scopeNote zetten.
- **Adressant.** Het veld is verplicht bij bijna elke beslissing, maar het begrip ontbreekt.
  `vhp-afstemming.md` §2 meldt dat al als open.
- **Rechtsbrononderdeel.** Het VHP vraagt verplicht een Codex-document en een Codex-artikel
  (numeriek). Een bijzondere vergunningsvoorwaarde of een RUP-voorschrift heeft geen
  Codex-artikel. Beslis naar welke bepaling we die doorsturen, en leg een tabel van ELI naar
  Codex-artikel aan.

### B9. Andere definities

- **Overtreder** (r. 1047). "Betrokken bij" is te ruim: het dekt ook de klager. Gebruik art. 27,
  §1: wie het feit "uitgevoerd, er opdracht toe gegeven of er medewerking aan verleend" heeft.
- **Handhavingsbeslissing** (r. 996).
  - De onmiddellijke inning is een beslissing van de toezichthouder (art. 87), niet van het parket
    of de beboetingsinstantie.
  - *Sepot* is dubbelzinnig: de seponering door het parket of het bestuurlijk sepot.
  - Art. 106 gebruikt "bestuurlijke handhavingsbeslissing" in een andere betekenis.
- **Handhavingsdossier** heeft twee betekenissen: ons dossier en de VHP-registratie. De
  procesregels in de scopeNote (r. 185, 195, 809) zijn modelregels. Ze horen in het
  beslisdocument.
- **GPBV-installatie** `broader` installatie (RIEPR) is een indeling tussen definities uit twee
  bronnen. Hoge- en lagedrempelinrichting hebben geen breder begrip. Voorstel: *Seveso-inrichting*
  als breder begrip.

---

## C. Klein

- **Kadastraal perceel** (r. 1082) is `related` *hoedanigheid*: waarschijnlijk een vergissing,
  bedoeld is *locatie*.
- **Vergunninghouder.** De definitie gebruikt "van een begin- tot een einddatum", terwijl de
  omgevingsvergunning voor onbepaalde duur geldt (Omgevingsvergunningsdecreet, art. 68). Verwijs
  liever naar de overdracht (art. 79).
- **Klasse.** VLAREL kent geen klassen van erkenningen. Gebruik *indelingsklasse* als
  voorkeursterm, of markeer het tweede gebruik als spraakgebruik van de business.
- **Handeling** (VCRO) is een homoniem van het algemene "handeling" bij toezicht. Gebruik
  *stedenbouwkundige handeling* als voorkeursterm.
- **Inspecteur** als altLabel van *toezichthouder* botst met de *stedenbouwkundige inspecteur*,
  die herstelinstantie is. Maak het een hiddenLabel. Eén persoon kan bovendien beide rollen hebben
  (DABM, art. 16.1.3).
- **Inperkende maatregel** hoort ook bij het herstel (art. 52, art. 48, §4): voeg een `related`
  naar *publieke herstelmaatregel* toe.
- **Normschending.** De lokale teksten (DABM, VCRO, Omgevingshandhavingsbesluit) duiden geen
  normschendingen aan. Vermeld dat in de scopeNote en bouw er geen proces op.
- **Hoge- en lagedrempelinrichting.** De definities staan als letterlijk, maar zijn licht
  herschreven (sommatieregel, noot 4).
- **DABM art. 16.1.1.** De lokale kopie geldt tot 02/12/2026: haal de tekst opnieuw op.
- **Attest van doorhaling** (art. 85, §3) ontbreekt naast het attest van uitvoering.
- **Vorm.**
  - Definities beginnen nu eens met een lidwoord, dan weer zonder.
  - Sommige altLabels zijn alleen een meervoud.
  - `narrower` staat er naast `broader` maar bij 3 van de ongeveer 20 hiërarchieën.
- **VCRO-bouwtermen** (herbouwen, verkrot, …) mogen in de thesaurus blijven, maar hoeven niet
  gemodelleerd te worden.

---

## D. Nu te beslissen, vóór de datavoorbeelden

1. **Begin van een handhavingsdossier.** Ook bij een waarschuwing? Gaat de dreigende schending
   naar het VHP of niet? Wat is een nieuw feit bij een voortdurende inbreuk? (A1, A4)
2. **Stamdossier.** Per exploitatie of per exploitant? Een eigen klasse of een
   `dossier:Dossier`? Hoe gaan we om met toezicht op wie geen exploitant is? (A2)
3. **Hoedanigheid.** Twee lijsten (VHP-rol en hoedanigheid), als rol gedefinieerd? Wat met
   exploitant, vergunninghouder en de klager (privacy)? (A3)
4. **Afsluiten.** Twee sporen per vastgesteld feit, met automatisch verval? (A4)
5. **Beslissing en document.** Geldt de regel "beslissing = handeling, bestuursdocument =
   neerslag"? Komen *stuk*, de verslagen en de instrumenten van art. 10 en 49 erbij? (A1, B2)
6. **Aanleiding.** Een object met een codelijst *reden*, aangevuld met het handhavingsverzoek?
   (B4)
7. **Planning en termijnen.** Komen de wettelijke termen en een begrip *wettelijke termijn* erbij?
   (B7)

**Om de afbakening te testen.** Eén datavoorbeeld dat A1, A2 en A4 samen test: een GPBV-bedrijf dat
wordt overgenomen, een waarschuwing die niet wordt opgevolgd, een pv bij het tweede bezoek en een
bestuurlijk herstelbevel.

**Vragen aan het VHP.**
- Mag `vastgesteldFeitIds` van een maatregelendossier over meerdere handhavingsdossiers heen gaan?
- Welk basisregister hoort bij `perceel.objectId`?
- In welk CRS staan de coördinaten van een `PointDto`?
