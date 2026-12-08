# Voorstel van begrippen voor de thesaurus

Bron: [`bronnen/domeinmodel/domeinmodel algemeen_versie5OSLO.drawio`](bronnen/domeinmodel/domeinmodel%20algemeen_versie5OSLO.drawio)
(één pagina, conceptueel domeinmodel, versie 5).

Het schema geeft **termen, attributen en waardelijsten, maar geen definities**. Het is een
**ruwe schets** en bevat wellicht fouten (03/12/2026): we nemen er de termen uit die de business
gebruikt, niet de pijlen, labels, attributen of kardinaliteiten. Een relatie in het schema is
hoogstens een hint; ze komt niet als feit in een scopeNote en geeft geen open vraag. Dit voorstel
verzamelt per kandidaat-begrip wat het schema zegt. De kolom *Definitie* vult de business in; pas
dan gaat een begrip naar de thesaurus (`inspectie_thesaurus.ttl`), want elk begrip daar heeft een
definitie en een bron.

De begrippen waarvoor de regelgeving een definitie geeft, staan al in de thesaurus (zie
§6); in de tabellen staat dan *in de thesaurus* met het artikel.

**Bron van een definitie** (beslist 03/12/2026). Een definitie komt uit de eerste bron in deze
volgorde die er een geeft:

1. **regelgeving**: Kaderdecreet Vlaamse Handhaving, DABM, VCRO, VLAREL, … (`analyse/bronnen/regelgeving/`);
2. **een bestaand model of register**: OSLO, RIEPR, AP Omgevingsvergunning, de codelijsten van het
   VHP, ELI; op de grens met het VHP is dat de VHP-betekenis (`analyse/vhp-afstemming.md`);
3. **de business**: toelichting bij het domeinmodel, workshop of interne handleiding.

Letterlijk overnemen waar dat kan. Een definitie die we zelf afleiden uit een artikel of model
(omdat de bron de term gebruikt zonder hem te definiëren), krijgt een scopeNote die dat zegt.
Een term die in geen enkele bron staat, nemen we niet op als begrip.

Afspraken voor dit voorstel:

- **Voorkeursterm** in het enkelvoud, kleine letter, zoals de business hem gebruikt. Varianten uit
  het schema (meervoud, tussen haakjes) staan bij *Synoniemen / in het schema*.
- De **OSLO-klasse** die het schema tussen haakjes vermeldt (bv. `controle (Activiteit)`), is een
  modelhint voor later en komt niet in de thesaurus: die blijft businesstaal. Ze staat hier in de
  kolom *Modelhint*.
- **Waarden van een attribuut** (bv. *klacht*, *melding*) worden engere begrippen van het begrip
  waarover ze gaan, of een eigen begrip als ze een zelfstandige betekenis hebben.
- Kolom **Vraag**: wat het schema open laat of wat uit de notities volgt.

---

## 1. Inspectie en handhaving

De omkaderde zone met de labels *handhaving* en *VHP*.

| Voorkeursterm | Synoniemen / in het schema | Wat het schema zegt | Modelhint | Definitie | Vraag |
|---|---|---|---|---|---|
| inspectiedossier | `inspectiedossier (Zaak)` | bestaat pas met minstens één aanleiding; kan pas afgesloten worden met minstens één vaststelling | Zaak | in de thesaurus als *handhavingsdossier* (VHP-term, 03/12/2026), met *inspectiedossier* als verborgen label. Afbakening, beslist (03/12/2026): één inspectiedossier per aanvankelijk pv of verslag van vaststelling, met zijn navolgende stukken; het begint met dat aanvankelijk stuk en eindigt wanneer de vastgestelde feiten erin afgehandeld zijn (herstel nagegaan, definitieve beslissing of sepot). Nieuwe feiten, ook bij een opvolgende controle, openen altijd een nieuw dossier; de opvolging van oudere feiten gaat met een navolgend stuk naar het oude dossier. Zo blijft een handhavingsdossier klein, ook als een bedrijf jaren wordt opgevolgd; één op één met een handhavingsdossier in het VHP. De regels *bestaat pas met minstens één aanleiding* en *kan pas afgesloten worden met minstens één vaststelling* vervallen | ~~Een eigen begrip *inspectiedossier*, of de VHP-term *handhavingsdossier* volgen?~~ Beslist (03/12/2026): de VHP-term volgen; *handhavingsdossier* staat in de thesaurus, met *inspectiedossier* als verborgen label. |
| stamdossier | `stamdossier (dossier)` | — | dossier | in de thesaurus (business-analyse, 02/12/2026): dossier dat de gegevens over één exploitant bundelt; taken worden eraan gekoppeld. Draagt de opvolging over jaren: aanleidingen, taken, controles, controleverslagen en de inspectiedossiers van de exploitant (03/12/2026) | |
| aanleiding | `aanleiding (activiteitencontext)` | titel, omschrijving, type, reden, status *open / afgehandeld / doorgestuurd*; kan leiden tot een taak | Activiteitencontext (herzien 08/12/2026; op 02/12/2026 doorgehaald) | in de thesaurus (business-analyse, 02/12/2026): reden waarom toezicht wordt opgestart (volgens planning, klacht, melding, incident; *volgens planning* vervangt *geplande controle* als type, 08/12/2026); kan leiden tot een taak. Meerdere aanleidingen kunnen tot één controle leiden, bv. meerdere klachten over geurhinder bij hetzelfde bedrijf (08/12/2026). Afhandeling op drie manieren (08/12/2026): met een controle (afgehandeld), door doorsturen naar een andere bevoegde instantie (doorgestuurd), of afsluiten zonder gevolg (nieuw ten opzichte van de status in het domeinmodel) | ~~Is de activiteitencontext de controle of de aanleiding?~~ ~~Beantwoord (02/12/2026): geen van beide.~~ Herzien (08/12/2026): ook de aanleiding is een activiteitcontext; stukken worden eraan verbonden, bv. de e-mail waarmee een klacht binnenkomt. In OSLO Dossier is `dossier:ActiviteitContext` een gekwalificeerde relatie (`prov:EntityInfluence`) naar een `prov:Activity`; hoe de aanleiding daarin past, is een modelkeuze voor de datavoorbeelden. ~~Open: is *opvragen info externen* een reden van een aanleiding, of een stap binnen een controle?~~ Beantwoord (04/12/2026): een stap binnen een controle, geen reden van een aanleiding; geen eigen begrip (scopeNote bij *controle* en *melding*). |
| proactieve aanleiding | type *proactief* | waarde van *type* van aanleiding | | geen begrip (03/12/2026): volgt uit de *reden* (volgens planning); het attribuut *type* van een aanleiding vervalt | |
| reactieve aanleiding | type *reactief* | waarde van *type* van aanleiding | | geen begrip (03/12/2026): volgt uit de *reden* (klacht, melding, incident) | |
| geplande controle | reden *geplande controle* | waarde van *reden* van aanleiding | | ~~in de thesaurus~~ Geschrapt (08/12/2026): als type van aanleiding vervangen door *volgens planning*; *voorbereid* (in het domeinmodel *gepland*) is een status van een controle, geen begrip. De juridische context (routinematige controle) staat nu bij *volgens planning*. Eerder: ~~controle volgens een inspectieprogramma of planning, niet na klacht, melding of incident. Niet hetzelfde als een controle met status *gepland* (andere as: reden tegenover verloop). Alternatief label *routinematige controle* (Omgevingshandhavingsbesluit, bijlage 5, art. 4; 03/12/2026). De niet-routinematige controle (art. 6) is een controle na een reactieve aanleiding, geen apart begrip~~ | Volgt het type *proactief / reactief* uit de reden (gepland = proactief; klacht, melding, incident = reactief)? |
| klacht | reden *klacht* | waarde van *reden* van aanleiding | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): aanleiding waarbij iemand die hinder of schade ondervindt of verwacht, de inspectiedienst inlicht; het onderscheid met *melding* (wie inlicht) is ons voorstel | |
| melding | reden *melding* | waarde van *reden* van aanleiding | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): aanleiding waarbij een overheid, een andere dienst of de exploitant zelf inlicht over een mogelijke schending; niet de melding van uitvoering (Kaderdecreet, art. 72) | |
| incident | reden *incident* | waarde van *reden* van aanleiding | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): onvoorziene gebeurtenis bij een exploitatie die de mens of het milieu aanzienlijk kan beïnvloeden (DABM, art. 5.4.9, §2; Omgevingshandhavingsbesluit, bijlage 5, art. 6 en 9) | |
| volgens planning | reden *geplande controle* | waarde van *reden* van aanleiding | | in de thesaurus (definitie afgeleid, 08/12/2026): aanleiding waarbij toezicht wordt opgestart volgens een inspectieprogramma of planning; vervangt *geplande controle* als type van aanleiding; *geplande controle* is geen begrip meer (08/12/2026) | |
| controle | `controle (Activiteit)` | type, chronologie, korte omschrijving, start en eind (tijdstempel), status *gepland / open / afgesloten*; gebeurt volgens een inspectietype; genereert 0..1 … | Activiteit | in de thesaurus (business-analyse, 02/12/2026): handeling van toezicht door een toezichthouder, enger dan *toezicht*. Aanvulling (03/12/2026): het Omgevingshandhavingsbesluit (bijlage 5, art. 1) definieert controle voor GPBV-installaties ruimer, als *alle acties* van de toezichthouders; die definitie geldt alleen in dat hoofdstuk en staat in de scopeNote. Status (08/12/2026): *voorbereid* (vervangt *gepland*), *open*, *afgesloten*, in die volgorde; de voorbereiding kan overgeslagen worden. Verruimd (08/12/2026): niet beperkt tot een exploitatie; ook stedenbouwkundige handelingen en hun gevolgen op een goed (VCRO, art. 6.2.1 en 6.2.2) | Na elk bezoek ter plaatse aan een GPBV-installatie is een verslag verplicht (bijlage 5, art. 7): bevindingen over de naleving en conclusies over verdere maatregelen; binnen 60 dagen aan de exploitant, binnen vier maanden openbaar. ~~Eisen voor het controleverslag in de applicatie: gelden ze ook buiten GPBV?~~ Beantwoord (03/12/2026): nee. Buiten GPBV is een controleverslag facultatief (Kaderdecreet, art. 9, §2: vaststellingen zonder misdrijf, inbreuk of normschending *kunnen* erin), zonder termijn of openbaarmaking; het is een elektronisch bestuursdocument met handtekening, bewaard in het digitaal klassement (art. 4) en een type bestuursdocument van het VHP (`CONTROLEVERSLAG`). Seveso heeft een eigen regel: de conclusies en de corrigerende acties gaan binnen vier maanden naar de exploitant, zonder openbaarmaking (samenwerkingsakkoord van 16 februari 2016, art. 33, §7). De applicatie moet dus per regeling andere termijnen kunnen volgen |
| administratieve controle | type *administratief* | waarde van *type* van controle | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): controle zonder bezoek ter plaatse, op basis van stukken en gegevens | |
| terreincontrole | type *terrein* | waarde van *type* van controle | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): controle met een bezoek ter plaatse, bv. bij een exploitatie of op het goed waar stedenbouwkundige handelingen worden of werden uitgevoerd (verruimd 08/12/2026) | |
| zelfcontrole | type *zelfcontrole* | waarde van *type* van controle | | in de thesaurus (VLAREM II, art. 4.1.8.1, 4.2.5.2.1 en 4.2.5.3.1; definitie afgeleid, 03/12/2026): monsternames, metingen en analyses van de exploitant zelf of van een erkend laboratorium, met de resultaten ter inzage van de toezichthouder; geen soort controle. Het type controle *zelfcontrole* is het nakijken van die resultaten door een toezichthouder | ~~Welke definitie geeft de business aan *zelfcontrole*? Staat er een in VLAREM II?~~ Beantwoord (03/12/2026): VLAREM II gebruikt de term zonder definitie; de definitie is afgeleid. ~~Te bevestigen door de business~~ Geen vraag aan de business (03/12/2026): de scopeNote zegt dat de definitie afgeleid is |
| aanvankelijke controle | chronologie *aanvankelijk* | waarde van *chronologie* (ook bij actiepunt) | | geen begrip (03/12/2026): *aanvankelijk* is een eigenschap van het pv en het verslag van vaststelling (VHP `TypePvEnum`), niet van de controle; nieuwe feiten komen altijd in een aanvankelijk pv of verslag van vaststelling | ~~Heeft de *chronologie* van een actiepunt dan nog een betekenis?~~ Beslist (03/12/2026): nee, ook bij het actiepunt vervalt de chronologie (zie de rij *actiepunt*). |
| opvolgende controle | chronologie *opvolgend* | idem | | geen begrip (03/12/2026): *navolgend* is een eigenschap van het pv en het verslag van vaststelling; een navolgend pv of verslag bevat alleen aanvullende inlichtingen over eerder vastgestelde feiten, nooit nieuwe feiten | |
| inspectietype | `Inspectietype (Procedure)` | code, naam, omschrijving, status *actief / niet-actief*, einddatum project, link naar formulier/wizard | Procedure | in de thesaurus (business-analyse, 02/12/2026): vaste werkwijze voor een soort controle, met een formulier of wizard; kan bij een gewestelijke handhavingsprioriteit horen (bestaande codelijst) | ~~Is een inspectietype soms een inspectiecampagne?~~ Beantwoord (02/12/2026): nee; *campagne* was een bedachte term, de business bedoelt de gewestelijke handhavingsprioriteit. ~~Open: waarop slaat *einddatum project*: is het inspectietype maar tijdelijk in gebruik, of hoort de datum bij de handhavingsprioriteit, die voor een periode geldt?~~ Beslist (03/12/2026): de einddatum hoort bij het inspectietype. Een inspectietype voor een tijdelijke actie mag tot die datum gebruikt worden; daarna worden er geen nieuwe controles meer volgens gepland. De einddatum is optioneel, en de status *niet-actief* blijft nodig om met de hand stop te zetten. De codelijst van de handhavingsprioriteiten heeft geen periode, en een inspectietype hoeft niet bij een prioriteit te horen. Geen begrip *project*. Notitie: *= EenheidVanWerk?* |
| vastgesteld feit | `vastgesteld feit` | titel, een attribuut zonder naam met de waarden *naleving / dreigende schending / inbreuk / misdrijf*, omschrijving, stukken, controle en inspecteur; verwijst naar een rechtsbrononderdeel, een vergunde toestand, een locatie en een perceel | NormatieveBepaling / Resultaat / VaststellingVergundeToestand | in de thesaurus (business-analyse, 02/12/2026): oordeel van een toezichthouder op basis van een of meer vaststellingen, dat aan het VHP wordt doorgegeven | Notitie bij *VaststellingVergundeToestand*: "onderdeel van vaststelling? geen zin om dit apart te houden". |
| vaststelling | in de notities | — | | in de thesaurus (business-analyse, 02/12/2026): wat een toezichthouder bij toezicht waarneemt en vastlegt, bv. op het terrein; niet elke vaststelling gaat naar het VHP | |
| naleving | waarde van het attribuut zonder naam van een vastgesteld feit | | | geen soort vastgesteld feit (02/12/2026): een controle zonder schending blijft in het controleverslag en gaat niet naar het VHP | |
| dreigende schending | idem | | | in de thesaurus (business-analyse, 02/12/2026): soort vastgesteld feit, een dreigende normschending, inbreuk of misdrijf; aan het VHP doorgegeven als *controle geen schending* | |
| inbreuk | idem | | | in de thesaurus (Kaderdecreet, art. 2, 17°); *milieu-inbreuk* (oude term, titel XVI DABM) als verborgen label (02/12/2026) | |
| misdrijf | idem | | | in de thesaurus (Kaderdecreet, art. 2, 19°); *milieumisdrijf* (oude term, titel XVI DABM) als verborgen label (02/12/2026) | |
| historiek van schendingen | `historiek schendingen` | titel, omschrijving, beoordeling; hangt aan een perceel | | niet overgenomen (03/12/2026): een overzicht van vroegere vastgestelde feiten, op te zoeken in de recidive-module van het VHP, ook op locatie (capakey, adres). Ook *vergunningenregister* (VCRO, art. 5.1.2) niet overgenomen: het houdt per perceel de pv's, aanmaningen en verslagen van vaststelling over ruimtelijke ordening bij, maar is een register van de gemeente (vhp-afstemming, vraag 10) | ~~Wat betekent *beoordeling* in het schema?~~ Beantwoord (03/12/2026): het attribuut hoort niet in het domeinmodel; de business wil alleen een historiek opbouwen van vroegere feiten, geen eigen beoordeling. ~~Wat is de rol van het *Vastgoedinformatieplatform (VIP)* in het domeinmodel?~~ Gesloten (03/12/2026): het VIP is een externe bron (§4), geen begrip; of de toepassing er gegevens aan doorgeeft of eruit ophaalt, is een vraag voor de koppelingen |
| maatregel | `maatregelen` | type, titel, omschrijving, uitvoeringstermijn, verantwoordelijke, datum afsluiting; volgt uit een instrument | | | *type* wordt de soort maatregel van het VHP (`SoortMaatregelEnum`; 02/12/2026)
| dwangsom | type *dwangsom* | waarde van *type* van maatregel | | in de thesaurus (Kaderdecreet, art. 52, 56, 60 en 65; definitie afgeleid): geen soort maatregel maar een eigenschap van een beslissing, zoals in het VHP (02/12/2026) | |
| actiepunt | `actiepunten (opvolgingen)`; synoniem *opvolging* | titel, omschrijving, uitvoeringstermijn, ~~chronologie~~, verantwoordelijke, status *open / afgesloten*, datum afsluiting; volgt uit een instrument; kan naar een ander actiepunt verwijzen | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026); geen VHP-term; de chronologie *aanvankelijk / opvolgend* vervalt (03/12/2026): of een actiepunt op een eerder actiepunt volgt (bv. een nieuwe termijn na niet-uitvoering), zegt de verwijzing naar dat actiepunt al; een apart attribuut zou ervan kunnen afwijken; het afsluiten van een actiepunt bij een VHP-beslissing kan een vervolgstap opleveren (attest van uitvoering, overeenkomst verlenging termijn; optioneel melding van uitvoering, attest van niet-uitvoering), beslist 03/12/2026, zie [`vhp-afstemming.md`](vhp-afstemming.md), §5, vraag 7 | Notitie: een annex van actiepunten moet aan een instrument (stuk) toegevoegd kunnen worden. |
| bestuursdocument | `Instrument (Stuk/activiteitencontext)`; *instrument* was een eigen, bedachte term | auteur (1..\*), datum (1..\*), identificator; leidt tot actiepunten en maatregelen | Stuk (de activiteitencontext verbindt het met een activiteit, zie *aanleiding*) | in de thesaurus (business-analyse, 02/12/2026): zelfde betekenis als in het VHP; soorten: alle waarden van de VHP-codelijst `TypeBestuursdocumentEnumV3`, ook stukken van het gerecht, het parket en derden | Notities: ~~is het werk om een bestuursdocument te maken een activiteit? Is het een soort procedurestap?~~ Beslist (03/12/2026): het opmaken, het opladen in het VHP en de kennisgeving van een bestuursdocument zijn elk een activiteit (of het procedurestappen in de zin van OSLO Dossier worden, beslissen de datavoorbeelden). ~~Welke VHP-types tellen mee?~~ Bijna elk type van `TypeBestuursdocumentEnumV3` zal in de praktijk gebruikt worden: geen engere betekenis. |
| taak | `taken (intern)` | titel, omschrijving, deadline, prioriteit, bijzondere opdracht/voorwaarden, status *open / gepland / afgerond*, datum open, datum afgesloten, toezichthouder | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): interne werkopdracht voor een toezichthouder, met een deadline en een prioriteit; kan horen bij een aanleiding, een controle, een stamdossier, een handhavingsdossier, een maatregelendossier, … | ~~Is een relatie *aanleiding – taak* rechtstreeks nodig?~~ Beslist (03/12/2026): een taak kan aan elk van die dingen hangen, niet alleen aan het stamdossier. |
| toezichthouder | `toezichthouder (Agent / sensor)`; in een attribuut ook *inspecteur* | naam, status *actief / niet-actief / uit dienst*, datum indiensttreding en uitdiensttreding, taken, hoedanigheid | Agent / Sensor | in de thesaurus (Kaderdecreet, art. 2, 30°); *inspecteur* als synoniem (02/12/2026) | |
| hoedanigheid | `Hoedanigheid (AgentInRol)` | rol | AgentInRol | in de thesaurus (business-analyse, 02/12/2026): rol van een andere belanghebbende bij een vastgesteld feit of publieke schade (aannemer, architect, bedrijfsleider, …); scherper dan de vrije `hoedanigheid` van het VHP | ~~Welke hoedanigheden horen in de lijst, en met welke omschrijving?~~ Beslist (03/12/2026): twee lagen. De VHP-rollen (vermoedelijke overtreder, inspectiedienst, parket, beboetingsinstantie, herstelinstantie, andere belanghebbende) volgen we; *parket* en *andere belanghebbende* zijn nieuwe begrippen. *Andere belanghebbende* wordt verfijnd met eigenaar, houder van een recht op het goed, opdrachtgever, ~~aannemer~~ (geschrapt 08/12/2026), architect, bedrijfsleider, burgerrechtelijk aansprakelijke onderneming, klager, exploitant, vergunninghouder en *andere* (vrije tekst); die waarde gaat als tekst naar het VHP-veld `hoedanigheid` (max. 100 tekens). |
| handhavingsbeslissing | `beslissing parket`; *beslissing van het parket* als synoniem | beslissing, datum kennisgeving, commentaar; hangt aan een vastgesteld feit en aan een taak | | in de thesaurus (VHP, 02/12/2026): beslissing van het parket of de beboetingsinstantie; soorten volgens het VHP (sepot, opsporingsonderzoek, bestuurlijke vervolging, onmiddellijke inning) | ~~Zijn alleen de beslissingen van het parket van belang, of ook die van de beboetingsinstantie?~~ Beslist (03/12/2026): beide; voor de toezichthouder telt het gevolg van het vastgesteld feit, wie er ook over beslist. *Beslissing van het parket* wordt een verborgen label (enger). Aanvulling (03/12/2026): in de meeste gevallen beslist de beboetingsinstantie (Kaderdecreet, art. 38). De onmiddellijke inning beslist een gemachtigde toezichthouder ter plaatse (art. 87); dat valt voorlopig buiten scope, omdat het in de praktijk niet gebeurt. |
| stuk | `Stukken` | auteur, naam, datum, identificator (informatieclassificatie), inhoud, tags, omschrijving | | | ~~Notitie: *inhoud = omschrijving?*~~ Beslist (03/12/2026): ja, één veld *inhoud* in de betekenis van het VHP (`metadata.inhoud`, verplicht): een korte beschrijving van waarover het stuk gaat; het bestand zelf is `documentinhoud`. *Omschrijving* vervalt. De VHP-API beschrijft het veld niet; de lezing volgt uit de naam en het onderscheid met `documentinhoud`. |
| stukonderdeel | `Stukonderdeel` | geen attributen | | | |
| representatie | `representatie` | bestandsformaat, bestandsgrootte, datum, identificator, naam | Representatie = `dcat:Distribution` (OSLO Dossier) | niet overgenomen (03/12/2026): een modelterm voor het bestand van een stuk, geen businesstaal | |
| rechtsbrononderdeel | `rechtsbrononderdeel (OSLO-wetgeving::Rechtsgrond)` | regelgeving (*verordening / VLAREM / VLAREM II / VLAREL / VLAREMA*), rubrieknummer, artikel, titel, omschrijving | Rechtsgrond; `eli:LegalResourceSubdivision` | in de thesaurus (VHP; definitie afgeleid, 03/12/2026): onderdeel van een rechtsbron (artikel, paragraaf, hoofdstuk, bijlage, aanhef) waarnaar een vastgesteld feit of een publieke schade verwijst; het rubrieknummer hoort bij *rubriek*, niet hier | ~~Notitie: er bestaat een werkschema *aard van de wetgeving*: is dat de VHP-codelijst van het type wetgevingsdocument (`TypeWetgevingDocumentEnum`)?~~ Beslist (03/12/2026): ja. De waarden in het schema mengen twee dingen: de concrete regeling (VLAREM II, VLAREL, VLAREMA, …) wordt aangeduid met het Codex-document (verplicht in het VHP, `referentieVlaamseCodexDocument`) en de ELI, zonder eigen lijst of begrip; de soort (bv. besluit van de Vlaamse Regering voor VLAREM II, verordening) is de *aard van de wetgeving*, met de VHP-codelijst `TypeWetgevingDocumentEnum`, en volgt uit de regeling. Te bevestigen door de business |
| belanghebbende | `Belanghebbende (Rol)` | geen attributen; een natuurlijke persoon of rechtspersoon in een rol; hangt aan een vergunning | Rol | in de thesaurus (VHP, 02/12/2026): elke betrokkene bij een vastgesteld feit of publieke schade, met een VHP-rol; de rollen bij een vergunning (exploitant, vergunninghouder, eigenaar, klager) worden hoedanigheden | ~~Welke rollen?~~ Beantwoord (02/12/2026) |
| agent met zakelijk recht | label `AgentMetZakelijkRecht` | label op een relatie | | geen begrip (modelhint, 02/12/2026): wordt de hoedanigheid *houder van een recht op het goed* (Kaderdecreet, art. 71) | |
| publieke organisatie | `OSLO-organisatie::PubliekeOrganisatie` | verantwoordelijke van een vaststelling van de vergunde toestand | PubliekeOrganisatie | *voorlopig niet opgenomen* (02/12/2026) | |

**Niet overgenomen als begrip:** *VHP*, het Vlaams Handhavingsplatform: een extern systeem waaraan
de toepassing vaststellingen en maatregelen doorgeeft (zie §4 en
[`vhp-afstemming.md`](vhp-afstemming.md)), geen begrip; *thema-specifieke gegevens (SSN SOSA)*
(een modelhint, geen businessterm); *herstelactie* (type van maatregel): een verzamelterm van de
business voor alles wat binnen een VHP-maatregelendossier valt; geschrapt, de VHP-termen volgen
(maatregelendossier, beslissing over publieke schade, soort maatregel; 02/12/2026); *historiek van
schendingen*: een overzicht van eerdere vastgestelde en vervolgde feiten, dat de toepassing opzoekt
in de recidive-module van het VHP (per belanghebbende en per locatie) en niet zelf bijhoudt
(03/12/2026); *representatie*: in OSLO Dossier het bestand waarin een stuk of stukonderdeel
beschikbaar is (`dcat:Distribution`); een modelterm voor fase 2, geen businesstaal (03/12/2026);
*ruimtelijke eenheid*: de klasse `RuimtelijkeEenheid` uit OSLO Perceel (erkende standaard
2020-06-18), naar ISO 19152 (LADM), superklasse van het kadastraal planperceel; een modelterm voor
fase 2 (03/12/2026).

## 2. Exploitatie, vergunning en betrokkenen

De omkaderde zone bovenaan, met gegevens uit het omgevingsloket.

| Voorkeursterm | Synoniemen / in het schema | Wat het schema zegt | Modelhint | Definitie | Vraag |
|---|---|---|---|---|---|
| natuurlijke persoon | `natuurlijke persoon (OSLO-Persoon::Persoon)` | rijksregisternummer, voornaam, naam, nationaliteit; gegevens uit MAGDA | Persoon | | |
| rechtspersoon | `rechtspersoon (OSLO-Organisatie::Organisatie)` | ondernemingsnummer, rechtsvorm, naam, status, datum status, nationaliteit; gegevens uit de VKBO | Organisatie | | Notitie: nog ontbrekend volgens OSLO Organisatie: veranderingsgebeurtenissen (oprichting, fusie, splitsing, vervanging, stopzetting). |
| vestigingseenheid | `vestigingseenheden (AdresseerbaarObject)` | nummer, naam, adres | AdresseerbaarObject | | |
| btw-activiteit | `BTW-activiteiten` | nummer, naam, adres | | niet opgenomen (03/12/2026): gegevens uit de VKBO. **Beslist (03/12/2026): de attributen volgen volledig de KBO**, `activity.csv` in KBO Open Data ([Cookbook KBO Open Data](https://economie.fgov.be/sites/default/files/Files/Entreprises/KBO/Cookbook-KBO-Open-Data.pdf), versie R018.00): ondernemings- of vestigingseenheidsnummer (*EntityNumber*), soort activiteit (*ActivityGroup*, codetabel), NACE-versie (2003, 2008 of 2025), NACE-code (codetabel van die versie) en classificatie (hoofd-, neven- of hulpactiviteit). Een btw-activiteit is een activiteit van de soort btw; ze hangt aan een onderneming of een vestigingseenheid, niet alleen aan de rechtspersoon. De attributen *nummer, naam, adres* in het schema zijn die van *vestigingseenheid* | Uitgesteld naar de datavoorbeelden (03/12/2026): de code van de soort *btw* in de codetabel *ActivityGroup* (`code.csv` van KBO Open Data) opzoeken zodra een datavoorbeeld ze nodig heeft; geen vraag voor de thesaurus |
| overname | `overnames en dochterbedrijven` | start, eind, type relatie | | niet opgenomen (02/12/2026): gegevens uit de VKBO (*linken tussen entiteiten*); het type relatie volgt de KBO-codetabel, geen eigen lijst. Nodig voor de rechtsopvolger na een overname of fusie en voor de groepsstructuur | Uitgesteld naar de datavoorbeelden (03/12/2026): de KBO-codetabel van de linken tussen entiteiten ophalen zodra een datavoorbeeld ze nodig heeft; geen vraag voor de thesaurus |
| dochterbedrijf | idem | idem | | niet opgenomen (02/12/2026): zie *overname* | |
| vergunning | `Vergunningen` | klasse, vergunde toestand, toestandsdatum, start, eind, wijziging, vergunninghouder (met start en eind), exploitant | | | in de thesaurus (AP Omgevingsvergunning): toelating voor een activiteit, voor IIOA de exploitatie (02/12/2026)
| vergunningsklasse | *klasse 1/2/3* | waarde van een vergunning; gekoppeld aan de inrichting | | in de thesaurus als verborgen label bij *klasse* (DABM, art. 5.2.1; 03/12/2026): de klasse hoort bij de ingedeelde inrichting of activiteit, niet bij de vergunning | |
| vergunde toestand | `VergundeToestand`; waarden *vergund / tijdelijk ingetrokken / verlopen / ingetrokken* | voorwerp (locatie), toestandsdatum | VergundeToestand (AP Omgevingsvergunning) | | |
| vergunninghouder | relatie bij vergunning | start en eind | | in de thesaurus (business-analyse, 02/12/2026): op wiens naam een vergunning staat; een andere rol dan de exploitant | ~~Kan het Omgevingsvergunningsdecreet een wettelijke definitie geven?~~ Nagekeken (03/12/2026): nee, art. 2 definieert de term niet. Het decreet gebruikt hem wel naast de exploitant (art. 53, 79, 82/1, 89, 92, 93, 99, 105); de definitie uit de business-analyse blijft, met het decreet als bijkomende bron. |
| exploitant | relatie bij vergunning | — | | in de thesaurus (DABM, art. 5.1.1, 4°) | |
| ingedeelde inrichting of activiteit | `IIOA`; afkorting *IIOA* | inrichtingsnummer, indeling, Seveso-status | | in de thesaurus (DABM, art. 5.1.1, 8°) | |
| Seveso-inrichting | *seveso: hogedrempel / lagedrempel* | attribuut van de IIOA | | niet als apart begrip (03/12/2026): een inrichting is volgens het Seveso-samenwerkingsakkoord (art. 2, 1°) altijd een lage- of een hogedrempelinrichting; ze is het hele gebied van één exploitant, niet de inrichting van het DABM. Het attribuut *seveso* heet in de thesaurus *Seveso-indeling* (08/12/2026) | |
| Seveso-indeling | attribuut *seveso: hogedrempel / lagedrempel* | attribuut van de IIOA | | in de thesaurus (definitie afgeleid, 08/12/2026): indeling volgens de hoeveelheid gevaarlijke stoffen (bijlage 1 van het Seveso-samenwerkingsakkoord), met *lagedrempelinrichting* en *hogedrempelinrichting* als engere begrippen | |
| hogedrempelinrichting | waarde *hogedrempel* | | | in de thesaurus (Seveso-samenwerkingsakkoord van 16 februari 2016, art. 2, 3°; 03/12/2026) | |
| lagedrempelinrichting | waarde *lagedrempel* | | | in de thesaurus (Seveso-samenwerkingsakkoord van 16 februari 2016, art. 2, 2°; 03/12/2026) | |
| rubriek | `rubrieken` | rubrieknummer, start, in gebruik (datum) | VLAREM-rubriek | | |
| installatie | `installaties` | GPBV-installatie J/N, status *actief / slapend / niet-actief*, omschrijving; hoort bij een IIOA | (RIEPR) | in de thesaurus (definitie uit RIEPR, enger dan *terreinobject*, verwant aan *inrichting*). **In het domeinmodel bedoeld als GPBV-installatie** (02/12/2026): de entiteit wordt beter *GPBV-installatie* genoemd; het attribuut *GPBV-installatie J/N* is dan overbodig. | |
| terreinobject | `terreinobjecten` | dezelfde attributen als installatie | | in de thesaurus (business-analyse, 02/12/2026): fysiek object op het terrein dat voor de inspectie van belang is; breder dan installatie; afgestemd op RIEPR: de systemen op een exploitatielocatie (installatie, emissiepunt, meetpunt, …) | |
| GPBV-installatie | *GPBV-installatie J/N* | attribuut van installatie; volgens de business is de entiteit *installatie* een GPBV-installatie | | in de thesaurus (DABM, art. 5.1.1, 6°), enger dan *installatie* | (GPBV: geïntegreerde preventie en bestrijding van verontreiniging) |
| voorwaarde | `voorwaarden` | algemene voorwaarden, specifieke voorwaarden, omschrijving; hoort bij een vergunning | | in de thesaurus als *milieuvoorwaarde* (DABM, art. 5.4.1), met *voorwaarde* als synoniem; drie soorten, apart zoals de wet (02/12/2026) | |
| algemene voorwaarde | waarde | | | in de thesaurus als *algemene milieuvoorwaarde* (DABM, art. 5.4.2): voor alle IIOA; geen synoniem van *sectorale voorwaarde* | |
| sectorale voorwaarde | in `voorwaarden / gebruikseisen / advies`: *sectorale voorwaarden ~ algemene gebruikseisen* | | | in de thesaurus als *sectorale milieuvoorwaarde* (DABM, art. 5.4.2): voor bepaalde types IIOA | |
| bijzondere voorwaarde | *specifieke voorwaarden ~ bijzondere gebruikseisen* | | | in de thesaurus als *bijzondere milieuvoorwaarde* (DABM, art. 5.4.6): in de omgevingsvergunning; *specifieke voorwaarde* is een synoniem | |
| gebruikseis | `voorwaarden / gebruikseisen / advies` | algemene en bijzondere gebruikseisen | | in de thesaurus (DABM, art. 5.6.5; VLAREL, hoofdstuk 8; definitie afgeleid, 03/12/2026): eis waaraan het gebruik van een erkenning is onderworpen; de tegenhanger van de milieuvoorwaarde bij een IIOA | |
| advies | idem | — | | | |
| erkenning | `erkenningen (toelating)`; synoniem *toelating* | erkenningsnummer, regelgeving (*VLAREL / VLAREMA / Europese richtlijn*), type, rubriek, uitgegeven door, eerste of volgend gebruik, start, eind | | in de thesaurus (DABM, art. 5.6.2; VLAREL): toelating vooraf om bepaalde functies uit te oefenen, opleidingen te verstrekken, monsters te nemen of metingen en analyses uit te voeren (03/12/2026). *Toelating* niet als synoniem: ook een vergunning is een toelating | Notitie: inclusief inzamelregistratie en grondstoffenverklaring (staat in de scopeNote). |
| discipline | `disciplines / activiteiten / categorie / klassen` | geen attributen; staat bij de erkenningen | | beantwoord (03/12/2026): vier verschillende dingen, samen omdat ze alle vier zeggen wat een persoon of bedrijf mag of kan uitvoeren; geen gemeenschappelijk begrip. In de thesaurus: *categorie van erkenning* (DABM, art. 5.6.2; VLAREL, art. 6), *discipline*, met deeldomein en pakket (VLAREL, art. 4 en 6), en *klasse* 1, 2 of 3 van een inrichting of activiteit (DABM, art. 5.2.1). *Activiteit* is de *ingedeelde inrichting of activiteit* (DABM, art. 5.1.1, 8°) | |
| autorisatie (REACH) | `Authorisaties (REACH)` | stof (bijlage XIV), status *expired / withdrawn / valid*, upstream/downstream, start, eind | | | |
| aanwezigheid van een stof (REACH) | `aanwezigheid stof (REACH)` | restrictie / autorisatie / intermediair, stof (bijlage XIV of XVII), datum, voorwaarden | | | |
| risicoklasse | `risicoklasse` | relaties met de labels *RIE* (naar GPBV-installatie), *seveso* (naar vergunningsklasse) en *ander* (naar rechtspersoon) | in de thesaurus (definitie afgeleid, 03/12/2026): inschatting door de inspectie van het risico van een exploitatie, op basis van onder meer de gevolgen van de activiteiten, de naleving in het verleden (recidive, pv's) en EMAS; hangt aan de exploitatie (beslist 03/12/2026). Wettelijke basis voor GPBV en Seveso: Omgevingshandhavingsbesluit, bijlage 5, art. 4 en 5; Seveso-samenwerkingsakkoord, art. 33, §4 | Geen open vraag meer (03/12/2026). Niet te verwarren met de klasse uit de indelingslijst (klasse 1, 2 of 3): die volgt uit officiële gegevens en bepaalt mee wie toezicht houdt (Omgevingshandhavingsbesluit, art. 6, §4: geen lokale toezichthouders voor klasse 1). Ook niet met de biologische risicoklassen 1 tot 4 voor GGO's (VLAREM II, bijlage 5.51.3) |
| kadastraal perceel | `KadastraalPatrimoniumperceel (Object)`, `KadastraalPlanperceel` | kadasternummer, datum bijwerking, geometrie | Object | in de thesaurus (MAGDA, domein kadaster; 03/12/2026): het planperceel, met geometrie en capakey; *planperceel* als synoniem. Eén begrip: de partitie (patrimonium- of administratief perceel, met gebruik en eigendom) wordt niet opgenomen, de eigenaars worden via MAGDA opgezocht | |
| locatie | `locatie (OSLO-Adres::Adres)`, `locatie (duplicaat)` | punt, vector; bij IIOA, vestigingseenheid en installatie | Adres; `dct:Location` | in de thesaurus (DCTERMS, VHP; 03/12/2026): ruimtelijk gebied of benoemde plaats, aangeduid met een identificator uit een basisregister (gebouw, gebouweenheid, perceel, adres) of niet gespecificeerd (punt, begrenzing) | ~~Altijd een identificator vragen, of ook een punt of vlak toelaten?~~ Beslist (03/12/2026): de registratie in het VHP is leidend (vhp-afstemming, §5, vraag 8) |
| ruimtelijke eenheid | `RuimtelijkeEenheid` | dimensie, geldigheidsperiode, geometrie, identificator, landgebruik, niveau, oppervlakte, type | `perceel:RuimtelijkeEenheid` (OSLO Perceel) | niet overgenomen (03/12/2026): een modelterm voor fase 2, geen businesstaal. Definitie in OSLO Perceel (naar ISO 19152, LADM): één of meer gebieden van land en/of water, of één of meer volumes ruimte, afgebakend voor een bepaald doel; superklasse van *Kadastraal Planperceel* | ~~Uit welk model komt deze klasse?~~ Beantwoord (03/12/2026): uit [OSLO Perceel](https://data.vlaanderen.be/doc/applicatieprofiel/perceel). Notitie voor de datavoorbeelden: het type van een ruimtelijke eenheid (o.a. vervuilingsperceel, openbaar domein) laat toe een gebied aan te duiden dat geen kadastraal perceel is |

**Niet overgenomen als begrip:** *bijzonder terreinobject* (label in de zone *emissies*; vervalt,
02/12/2026).

## 3. Emissies en staalname

De blauwe zone.

| Voorkeursterm | Synoniemen / in het schema | Wat het schema zegt | Modelhint | Definitie | Vraag |
|---|---|---|---|---|---|
| emissiepunt | `emissiepunten` | type *lucht / water / afval*, X,Y-coördinaat | (RIEPR) | in de thesaurus (definitie uit RIEPR, enger dan *terreinobject*) | |
| lozingsnorm | `lozingsnormen` | geen attributen | | | |
| analyseopdracht | `analyse-opdracht` | parameters, staalnummer, recipiënt, labo; hoort bij een emissiepunt | | in de thesaurus (definitie afgeleid, voorstel, 03/12/2026): opdracht aan een laboratorium om een staal te analyseren op bepaalde parameters (Kaderdecreet, art. 15, §1, 2°) | |
| staal | *staalnummer* | attribuut van analyseopdracht | | | |
| recipiënt | attribuut | | | | |
| labo | attribuut | | | in de thesaurus als *laboratorium*, met *labo* als synoniem (definitie afgeleid, 03/12/2026): een erkend laboratorium (VLAREL, art. 6, 5°) of het referentielaboratorium van het Vlaamse Gewest | |

## 4. Externe bronnen: geen begrippen

Systemen en registers die de toepassing raadpleegt. Ze worden bronnen van gegevens, geen begrippen
van de thesaurus:

| Zone | Bronnen |
|---|---|
| ondernemingen | VKBO (rechtspersoon, vestigingseenheden, btw-activiteiten, overnames en dochterbedrijven) |
| personen | MAGDA |
| vergunningen | omgevingsloket |
| ruimtelijke ordening | Datavindplaats, RO-viewer (gewestplan, vogelrichtlijngebied, RUP, overstromingsgebied) |
| regelgeving | codex, EMIS (VITO), EUR-Lex |
| handhaving | Vlaams Handhavingsplatform (VHP): ontvangt vaststellingen en maatregelen/herstel; zie [`vhp-afstemming.md`](vhp-afstemming.md) |
| overige | informatie van gemeente, ANB, politie en intercommunale (niet-gestructureerd); Vastgoedinformatieplatform (VIP) |

*Gewestplan*, *RUP*, *vogelrichtlijngebied* en *overstromingsgebied* kunnen toch begrippen worden
als een vastgesteld feit of een aanleiding ernaar verwijst.

## 5. Vragen aan de business, samengevat

1. ~~Definities voor alle begrippen hierboven: uit welke bron (regelgeving, interne handleiding,
   workshop)?~~ Beantwoord (03/12/2026): eerst regelgeving, dan een bestaand model of register,
   dan de business (zie de inleiding). Van de business is nog een definitie nodig voor de termen
   waar regelgeving en bestaande modellen niets geven: *klacht, melding, incident, proactieve en
   reactieve aanleiding, administratieve controle, terreincontrole, actiepunt, taak, analyseopdracht* en *labo*. Nagekeken (03/12/2026): de regelgeving in
   `analyse/bronnen/regelgeving` (DABM, Kaderdecreet, VCRO, VLAREL, VLAREM II, Omgevingshandhavingsbesluit,
   Seveso-samenwerkingsakkoord) definieert geen van deze termen; *klacht*, *melding* en *incident* komen
   er alleen in andere of ongedefinieerde betekenissen in voor (bv. klachten bij een erkend
   opleidingscentrum, de melding van een ingedeelde inrichting). ~~Ze blijven vragen aan de business.~~ Beslist (03/12/2026): we stellen zelf een definitie voor, afgeleid uit het domeinmodel en de regelgeving, en sturen geen open vragen naar de business; de scopeNote van elk begrip zegt dat de definitie afgeleid is. *Proactief* en *reactief* worden geen begrip: ze volgen uit de reden van een aanleiding. *Labo* staat als synoniem van *laboratorium* (VLAREL), en *attest van uitvoering* (Kaderdecreet, art. 72) is toegevoegd. Een eerste indeling van de andere termen
   zonder definitie: uit de regelgeving *rubriek* (indelingslijst), *autorisatie* en *aanwezigheid van een stof* (REACH, Verordening (EG)
   nr. 1907/2006); uit een bestaand model *natuurlijke persoon, rechtspersoon, vestigingseenheid*
   (OSLO, KBO), *stuk* en *stukonderdeel* (OSLO Dossier) en *staal* (SOSA).
2. ~~*Vastgesteld feit* en *vaststelling*: synoniemen?~~ Beantwoord (02/12/2026): nee. Een
   vaststelling is wat een toezichthouder waarneemt; een vastgesteld feit is het oordeel daarover dat
   naar het VHP gaat.
3. ~~*Toezichthouder* en *inspecteur*: synoniemen?~~ Beantwoord (02/12/2026): ja; *inspecteur* is
   een synoniem van *toezichthouder*, niet te verwarren met de stedenbouwkundige inspecteur.
4. *Inspectiedossier* en *stamdossier*: hoe verhouden ze zich? Deels beantwoord (02/12/2026): een
   stamdossier bundelt de gegevens over één exploitant, en taken hangen eraan. Het begrip
   *inspectiedossier* is voorlopig niet opgenomen. Beantwoord (03/12/2026): het domeinmodel noemt
   *inspectiedossier* wat het VHP een *handhavingsdossier* noemt; de VHP-term staat in de thesaurus. Het stamdossier draagt de
   opvolging over jaren (aanleidingen, taken, controles, controleverslagen); een inspectiedossier omvat één
   aanvankelijk pv of verslag van vaststelling met zijn navolgende stukken, één op één met een
   handhavingsdossier in het VHP (vhp-afstemming, §5, vraag 1).
5. ~~*Installatie* en *terreinobject*: wat is het verschil?~~ Beantwoord (02/12/2026): een
   terreinobject is elk fysiek object op het terrein dat voor de inspectie telt; een installatie is er
   één soort van.
6. ~~*Vergunninghouder* en *exploitant*: wat is het verschil?~~ Beantwoord (02/12/2026): twee rollen,
   vaak dezelfde persoon; de vergunninghouder heeft de vergunning op naam, de exploitant exploiteert.
7. Welke soorten *maatregel*, *hoedanigheid*, *belanghebbende* en *beslissing van het
   parket* zijn er? Deels beantwoord (02/12/2026): *maatregel* volgt de VHP-soort maatregel;
   *hoedanigheid* is de rol van een andere belanghebbende (aannemer, architect, bedrijfsleider,
   exploitant, vergunninghouder, eigenaar, klager, houder van een recht op het goed, …), de volledige
   lijst staat nog open; *belanghebbende* volgt de rollen van het VHP; de *beslissing van het parket*
   is de VHP-handhavingsbeslissing, met de soorten van het VHP.
8. ~~Waar staat *VHP* voor?~~ Beantwoord: het Vlaams Handhavingsplatform, een extern systeem (§4).

## 6. Uit de regelgeving

Op 30/11/2026 zijn 34 begrippen met hun wettelijke definitie in de thesaurus opgenomen, letterlijk
uit de bronnen in [`bronnen/regelgeving/`](bronnen/regelgeving/README.md). Elk begrip verwijst
naar het artikel en naar de ELI van het decreet:

- **[Kaderdecreet Vlaamse Handhaving](https://www.ejustice.just.fgov.be/eli/decreet/2023/07/14/2023044829/justel), art. 2** (28): administratieve regularisatie,
  beboetingsinstantie, bestuurlijke beveiligingsbeslissing, bestuurlijke herstelbeslissing,
  bestuurlijke sanctie, bestuurlijk sanctiedossier, bestuurlijk sepot, beveiligingsmaatregel,
  gedraging, hersteldossier, herstelinstantie, herstelschikking, inbreuk, inperkende maatregel,
  misdrijf, normschending, onregelmatigheid, opsporing, publieke herstelmaatregel, publieke schade,
  publiek verlies, referentietoestand, sanctiebeslissing, straf, toezicht, toezichthouder, Vlaamse
  inspectiedienst, Vlaamse regelgeving.
- **[DABM](https://www.ejustice.just.fgov.be/eli/decreet/1995/04/05/1995035716/justel)** (6): exploitant, GPBV-installatie, indelingslijst, ingedeelde inrichting of activiteit,
  inrichting (art. 5.1.1); milieuvoorschrift (art. 16.1.2, 7°).

Op 02/12/2026 toegevoegd uit de **[VCRO](https://www.ejustice.just.fgov.be/eli/decreet/2009/05/15/2009A35738/justel)** (30).
Geschrapt op 08/12/2026 (business): bouwvolume, herbouwen, hoofdzakelijk vergund, onderhoudswerk,
publiciteitsinrichting, stabiliteitswerk, verbouwen, verkavelen, verkrot, zonevreemde constructie,
vergunningenregister, en de hoedanigheid aannemer.

- geldend (22): handeling, functie, ruimtelijk kwetsbaar gebied, stedenbouwkundige ambtenaar,
  stedenbouwkundig voorschrift (art. 1.1.2); bestemmingsvoorschrift, bouwvolume, constructie,
  herbouwen, hoofdzakelijk vergund, onderhoudswerk, publiciteitsinrichting, stabiliteitswerk,
  verbouwen, verkavelen, verkrot, zonevreemde constructie (art. 4.1.1); vergunningenregister
  (art. 5.1.2); gewestelijke en gemeentelijke stedenbouwkundige inspecteur (art. 1.4.9, enger dan
  *herstelinstantie*); stedenbouwkundig misdrijf en stedenbouwkundige inbreuk (art. 6.2.1 en 6.2.2,
  verwijsdefinities, enger dan *misdrijf* en *inbreuk*);
- uit het Kaderdecreet, art. 52, als opvolger van VCRO-procedures (2): bestuursdwang en bestuurlijk
  herstelbevel (enger dan *bestuurlijke herstelbeslissing*, gelijk aan de VHP-waarden `BESTUURSDWANG`
  en `HERSTELBEVEL`);
- opgeheven op 1/4/2026 en vervangen door het Kaderdecreet (6): stakingsbevel, last onder dwangsom,
  minnelijke schikking, verbalisant ruimtelijke ordening, gewestelijke entiteit, Hoge Raad voor de
  Handhavingsuitvoering. Ze blijven als opgeheven begrip (`owl:deprecated`, `dct:isReplacedBy`,
  `skos:historyNote`) voor lopende en oude dossiers; zie
  [`bronnen/regelgeving/`](bronnen/regelgeving/README.md).

Niet opgenomen uit art. 2 van het Kaderdecreet: definities zonder band met het domeinmodel
(algemene verordening gegevensbescherming, beveiligde zending, elektronisch aangetekende zending,
Handhavingscollege, vervoermiddel, Vlaamse overheid, Vlaamse Toezichtcommissie).

Bredere en verwante begrippen volgen alleen uit de tekst van de definities: *inbreuk*, *misdrijf* en
*normschending* zijn "gedragingen" (enger dan *gedraging*); *beveiligingsmaatregelen* omvatten
*inperkende maatregelen*.

### Nieuwe vragen aan de business

1. ~~*Herstelactie* (type van maatregel in het domeinmodel): is dat een *publieke herstelmaatregel*?~~
   Beantwoord (02/12/2026): nee; *herstelactie* was een verzamelterm voor alles binnen een
   VHP-maatregelendossier. De term vervalt; de VHP-termen worden gevolgd (zie
   [`vhp-afstemming.md`](vhp-afstemming.md), §2). *Maatregelendossier* staat sinds 03/12/2026 in de
   thesaurus, met de VHP-definitie.
2. ~~*Dwangsom*: het Kaderdecreet definieert de dwangsom niet, maar verbindt ze aan een bestuurlijk
   herstelbevel en een herstelschikking (art. 52 en 60). Is een dwangsom in het domeinmodel een
   soort maatregel, of hoort ze bij de herstelbeslissing?~~ Beantwoord (02/12/2026): een eigenschap
   van een beslissing (herstel- of beveiligingsbevel, herstelschikking, rechterlijke beslissing), zoals
   in het Kaderdecreet en het VHP. Het *type* van een maatregel wordt de soort maatregel van het VHP.
3. ~~*Dreigende schending* (waarde van een vastgesteld feit): het Kaderdecreet spreekt van "dreigende
   normschendingen, inbreuken of misdrijven" (art. 10) en kent ook de *normschending*, die in de
   waardelijst ontbreekt. Moet *normschending* erbij?~~ Beantwoord (02/12/2026): ja, *normschending* is een soort
   vastgesteld feit (VHP); *dreigende schending* blijft als eigen soort, doorgegeven als *controle geen
   schending*; *naleving* is geen vastgesteld feit en gaat niet naar het VHP.
4. ~~*Controle* in het domeinmodel en *toezicht* in het Kaderdecreet: is een controle één handeling
   van toezicht?~~ Beantwoord (02/12/2026): ja, een controle is een afgebakende handeling van toezicht
   door een toezichthouder (enger begrip, `skos:broader` *toezicht*). ~~Open: valt een zelfcontrole door
   de exploitant (vraag bij *zelfcontrole*) en de controle van een herstelmelding door een
   herstelinstantie (Kaderdecreet, art. 72) ook onder *controle*?~~ Beantwoord (03/12/2026): de
   zelfcontrole van de exploitant (eigen metingen) is geen controle, het nakijken van de resultaten
   door een toezichthouder wel; het nagaan van een herstelmelding (art. 72) is een controle als een
   toezichthouder het doet. Een definitie van *zelfcontrole* is afgeleid uit VLAREM II (03/12/2026; §2, rij *zelfcontrole*).
5. ~~*Installatie* in het domeinmodel en *inrichting* in het DABM: hoe verhouden ze zich?~~
   Beantwoord (02/12/2026): ze overlappen, zonder hiërarchie. Een installatie is een inrichting als de
   indelingslijst ze omschrijft; niet elke inrichting is een installatie. De *installatie* van het
   domeinmodel is een GPBV-installatie. De lezing uit de
   bronnen:
   - het DABM noemt installaties als één soort inrichting: *inrichtingen* zijn "de bedrijven,
     werkplaatsen, opslagplaatsen, installaties, machines en toestellen, als omschreven in de
     indelingslijst" (art. 5.1.1, 9°). Een installatie is dan een inrichting zodra de
     indelingslijst ze omschrijft, en *installatie* is enger dan *inrichting*;
   - de *ingedeelde inrichting of activiteit* is het samenhangend technisch geheel op één locatie
     (art. 5.1.1, 8°); in het domeinmodel hoort een installatie bij een IIOA;
   - RIEPR definieert `riepr:Installatie` als "infrastructuur of een verzameling van infrastructuur
     op een bepaalde locatie die een specifieke functie vervult" en hangt de rubriek niet aan de
     installatie maar aan het proces (`riepr:rubriek`, domein `riepr:Proces`).

   ~~Wat is een *terreinobject*?~~ Beantwoord (02/12/2026): elk fysiek object op het terrein dat
   voor de inspectie telt, breder dan installatie.
6. ~~Instrumenten: zijn de documenten uit het Kaderdecreet de instrumenten uit het domeinmodel?~~
   Beantwoord (02/12/2026): *instrument* was een bedachte term en vervalt. Het begrip heet
   *bestuursdocument*, in dezelfde betekenis als in het VHP: alle 42 waarden van
   `TypeBestuursdocumentEnumV3`, ook stukken van het gerecht, het parket en derden (bv. een
   beslissingsfiche of een schriftelijk verweer), want toezichthouders en herstelinstanties laden
   die op in het VHP.
7. **Waarvoor wordt een vergunning verleend: voor een activiteit, of voor een installatie of
   inrichting?** Beantwoord (02/12/2026): voor de exploitatie van een IIOA (lezing A). *Vergund* is een
   eigenschap van de exploitatie; de toezichthouder toetst aan de vergunde toestand zowel wat er staat
   als wat er gebeurt. *Exploitatie* en *vergunning* staan in de thesaurus. Toelichting: Het AP Omgevingsvergunning kent geen installatie of inrichting: het voorwerp van
   een vergunning is een *Activiteit*, "geheel van handelingen die een of meerdere Rechtssubjecten
   binnen een welbepaald tijdsbestek en op een welbepaalde locatie ten uitvoer (willen) (laten)
   brengen […]", getypeerd met een *Juridische Categorie* (de rubriek). De analist van dat model
   leest "een vergunning voor een installatie of inrichting" als "een vergunning voor het uitbaten
   ervan". Het DABM formuleert het zo:
   - "Voor de **exploitatie** van een ingedeelde inrichting of activiteit van de eerste of de tweede
     klasse of voor de verandering ervan is een omgevingsvergunning vereist" (art. 5.2.1; derde
     klasse: een meldingsakte);
   - *exploiteren*: "het installeren, in werking stellen, gebruiken of in stand houden van
     ingedeelde inrichtingen of het aanvangen en uitvoeren van ingedeelde activiteiten"
     (art. 5.1.1, 5°).

   De wet verbindt de vergunning dus met de exploitatie, een handeling, van een inrichting of
   activiteit. Vragen aan de business: klopt die lezing ook in de praktijk van de inspectie? Toetst
   een toezichthouder een vaststelling aan de vergunde *exploitatie* (wat er gebeurt) of aan de
   vergunde *inrichting* (wat er staat)? En is *vergund* dan een eigenschap van de installatie, van
   de IIOA of van de exploitatie?
8. ~~*Overtreder*: de VCRO definieerde de overtreder tot 31/3/2026 (oud art. 6.1.1, 6°: wie het
   stedenbouwkundige misdrijf of de inbreuk heeft uitgevoerd, er opdracht toe heeft gegeven of er
   zijn medewerking aan heeft verleend). Het Kaderdecreet gebruikt de term zonder definitie, het VHP
   kent de *vermoedelijke overtreder*. Welke definitie geldt voor de toepassing?~~ Beantwoord
   (03/12/2026): beide begrippen in de thesaurus. *Overtreder*, met een definitie afgeleid uit het
   Kaderdecreet (art. 47: betrokken bij een misdrijf, een inbreuk of een normschending) en de
   VCRO-definitie als historyNote. *Vermoedelijke overtreder* (Kaderdecreet, art. 53, 58 en 96) is wat
   de toepassing vastlegt, gelijk aan de rol in het VHP (`skos:exactMatch`).
9. *Opgeheven procedures*: moeten oude dossiers (stakingsbevel, last onder dwangsom, minnelijke
   schikking van vóór 1/4/2026) in de toepassing worden opgenomen of omgezet, en hoe worden ze aan
   het VHP doorgegeven? Deels beantwoord (03/12/2026): opnemen met hun oude soort, niet omzetten.
   Volgens het Kaderdecreet worden procedures die vóór 1/4/2026 formeel waren opgestart afgehandeld
   volgens de oude regels (art. 105, §2), en behouden oude beslissingen hun rechtskracht; de huidige
   herstelinstantie voert ze uit (art. 106). Uitzondering: een herstelvordering die al bij het parket
   of de rechter lag, wordt beoordeeld volgens het Kaderdecreet (art. 105, §4). Wie vroeger verbaliseerde,
   is vijf jaar lang van rechtswege toezichthouder (art. 107). Beslist (03/12/2026): oude dossiers
   vallen voorlopig buiten scope; de nieuwe applicatie maakt alleen nieuwe dossiers en geeft geen
   oude dossiers aan het VHP door (vhp-afstemming, §5, vraag 9).
