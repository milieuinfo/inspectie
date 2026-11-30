# Voorstel van begrippen voor de thesaurus

Bron: [`bronnen/domeinmodel/domeinmodel algemeen_versie5OSLO.drawio`](bronnen/domeinmodel/domeinmodel%20algemeen_versie5OSLO.drawio)
(één pagina, conceptueel domeinmodel, versie 5).

Het schema geeft **termen, attributen en waardelijsten, maar geen definities**. Dit voorstel
verzamelt per kandidaat-begrip wat het schema zegt. De kolom *Definitie* vult de business in; pas
dan gaat een begrip naar de thesaurus (`inspectie_thesaurus.ttl`), want elk begrip daar heeft een
definitie en een bron.

De begrippen waarvoor de regelgeving een definitie geeft, staan al in de thesaurus (zie
§6); in de tabellen staat dan *in de thesaurus* met het artikel.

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
| inspectiedossier | `inspectiedossier (Zaak)` | bestaat pas met minstens één aanleiding; kan pas afgesloten worden met minstens één vaststelling | Zaak | | Hoe verhoudt het zich tot het *stamdossier*? |
| stamdossier | `stamdossier (dossier)` | — | dossier | | Wat bundelt een stamdossier: één exploitatie, één exploitant? Is er een relatie *taak – stamdossier* nodig (notitie: overzicht van openstaande taken per dossier)? |
| aanleiding | `aanleiding (activiteitencontext)` | titel, omschrijving, type, reden, status *open / afgehandeld / doorgestuurd*; kan leiden tot een taak | Activiteitencontext | | Notitie: is de activiteitencontext de controle of de aanleiding? |
| proactieve aanleiding | type *proactief* | waarde van *type* van aanleiding | | | |
| reactieve aanleiding | type *reactief* | waarde van *type* van aanleiding | | | |
| geplande controle | reden *geplande controle* | waarde van *reden* van aanleiding | | | Is dit hetzelfde als een *controle* met status *gepland*? |
| klacht | reden *klacht* | waarde van *reden* van aanleiding | | | |
| melding | reden *melding* | waarde van *reden* van aanleiding | | | |
| incident | reden *incident* | waarde van *reden* van aanleiding | | | |
| controle | `controle (Activiteit)` | type, chronologie, korte omschrijving, start en eind (tijdstempel), status *gepland / open / afgesloten*; gebeurt volgens een inspectietype; genereert 0..1 … | Activiteit | | Notitie: processtappen *voorbereidend, terrein, opvolgend*? Wat genereert een controle (de pijl wijst naar een attribuut)? |
| administratieve controle | type *administratief* | waarde van *type* van controle | | | |
| terreincontrole | type *terrein* | waarde van *type* van controle | | | |
| zelfcontrole | type *zelfcontrole* | waarde van *type* van controle | | | Wie voert ze uit: de exploitant? |
| aanvankelijke controle | chronologie *aanvankelijk* | waarde van *chronologie* (ook bij actiepunt) | | | |
| opvolgende controle | chronologie *opvolgend* | idem | | | |
| inspectietype | `Inspectietype (Procedure)` | code, naam, omschrijving, status *actief / niet-actief*, einddatum project, link naar formulier/wizard | Procedure | | Notitie: *= EenheidVanWerk?* Wat betekent *einddatum project*: is een inspectietype soms een inspectiecampagne? |
| vastgesteld feit | `vastgesteld feit`; in de notities ook *vaststelling* | titel, een attribuut zonder naam met de waarden *naleving / dreigende schending / inbreuk / misdrijf*, omschrijving, stukken, controle en inspecteur; verwijst naar een rechtsbrononderdeel, een vergunde toestand, een locatie en een perceel | NormatieveBepaling / Resultaat / VaststellingVergundeToestand | | Zijn *vastgesteld feit* en *vaststelling* synoniemen? Notitie bij *VaststellingVergundeToestand*: "onderdeel van vaststelling? geen zin om dit apart te houden". |
| naleving | waarde van het attribuut zonder naam van een vastgesteld feit | | | | |
| dreigende schending | idem | | | | |
| inbreuk | idem | | | in de thesaurus (Kaderdecreet, art. 2, 17°) | Verschil met *milieu-inbreuk* uit de regelgeving? |
| misdrijf | idem | | | in de thesaurus (Kaderdecreet, art. 2, 19°) | Verschil met *milieumisdrijf* uit de regelgeving? |
| historiek van schendingen | `historiek schendingen` | titel, omschrijving, beoordeling; hangt aan een perceel | | | Is dit een eigen begrip, of een overzicht van vroegere vastgestelde feiten? |
| maatregel | `maatregelen` | type, titel, omschrijving, uitvoeringstermijn, verantwoordelijke, datum afsluiting; volgt uit een instrument | | | |
| herstelactie | type *herstelactie* | waarde van *type* van maatregel | | | |
| dwangsom | type *dwangsom* | waarde van *type* van maatregel | | | Zijn er nog andere soorten maatregelen (bestuurlijke geldboete, …)? |
| actiepunt | `actiepunten (opvolgingen)`; synoniem *opvolging* | titel, omschrijving, uitvoeringstermijn, chronologie, verantwoordelijke, status *open / afgesloten*, datum afsluiting; volgt uit een instrument; kan naar een ander actiepunt verwijzen | | | Notitie: een annex van actiepunten moet aan een instrument (stuk) toegevoegd kunnen worden. |
| instrument | `Instrument (Stuk/activiteitencontext)` | auteur (1..\*), datum (1..\*), identificator; leidt tot actiepunten en maatregelen | Stuk / Activiteitencontext | | Welke instrumenten zijn er (aanmaning, verslag van vaststelling, proces-verbaal, …)? Notities: is het werk om een instrument te maken een activiteit? Is een instrument een soort procedurestap? |
| taak | `taken (intern)` | titel, omschrijving, deadline, prioriteit, bijzondere opdracht/voorwaarden, status *open / gepland / afgerond*, datum open, datum afgesloten, toezichthouder | | | Is een relatie *aanleiding – taak* rechtstreeks nodig? (notitie: ja, zeker als *taak – stamdossier* wegvalt) |
| toezichthouder | `toezichthouder (Agent / sensor)`; in een attribuut ook *inspecteur* | naam, status *actief / niet-actief / uit dienst*, datum indiensttreding en uitdiensttreding, taken, hoedanigheid | Agent / Sensor | in de thesaurus (Kaderdecreet, art. 2, 30°) | Zijn *toezichthouder* en *inspecteur* synoniemen? |
| hoedanigheid | `Hoedanigheid (AgentInRol)` | rol | AgentInRol | | Welke hoedanigheden zijn er? |
| beslissing van het parket | `beslissing parket` | beslissing, datum kennisgeving, commentaar; hangt aan een vastgesteld feit en aan een taak | | | Welke beslissingen zijn er (seponering, vervolging, …)? |
| stuk | `Stukken` | auteur, naam, datum, identificator (informatieclassificatie), inhoud, tags, omschrijving | | | Notitie: *inhoud = omschrijving?* |
| stukonderdeel | `Stukonderdeel` | geen attributen | | | |
| representatie | `representatie` | bestandsformaat, bestandsgrootte, datum, identificator, naam | | | Is dit businesstaal of een technisch begrip (het bestand van een stuk)? |
| rechtsbrononderdeel | `rechtsbrononderdeel (OSLO-wetgeving::Rechtsgrond)` | regelgeving (*verordening / VLAREM / VLAREM II / VLAREL / VLAREMA*), rubrieknummer, artikel, titel, omschrijving | Rechtsgrond | | Notitie: er bestaat een werkschema *aard van de wetgeving*, relevant? |
| belanghebbende | `Belanghebbende (Rol)` | geen attributen; een natuurlijke persoon of rechtspersoon in een rol; hangt aan een vergunning | Rol | | Welke rollen: exploitant, vergunninghouder, eigenaar, klager, …? |
| agent met zakelijk recht | label `AgentMetZakelijkRecht` | label op een relatie | | | Is dit een rol van een belanghebbende (eigenaar, erfpachter, …)? |
| publieke organisatie | `OSLO-organisatie::PubliekeOrganisatie` | verantwoordelijke van een vaststelling van de vergunde toestand | PubliekeOrganisatie | | Welke organisaties: de afdeling Handhaving, de gemeente, de politie, …? |

**Niet overgenomen als begrip:** *VHP* (label zonder uitleg in de zone van de inspectie: waar
staat het voor?), *thema-specifieke gegevens (SSN SOSA)* (een modelhint, geen businessterm).

## 2. Exploitatie, vergunning en betrokkenen

De omkaderde zone bovenaan, met gegevens uit het omgevingsloket.

| Voorkeursterm | Synoniemen / in het schema | Wat het schema zegt | Modelhint | Definitie | Vraag |
|---|---|---|---|---|---|
| natuurlijke persoon | `natuurlijke persoon (OSLO-Persoon::Persoon)` | rijksregisternummer, voornaam, naam, nationaliteit; gegevens uit MAGDA | Persoon | | |
| rechtspersoon | `rechtspersoon (OSLO-Organisatie::Organisatie)` | ondernemingsnummer, rechtsvorm, naam, status, datum status, nationaliteit; gegevens uit de VKBO | Organisatie | | Notitie: nog ontbrekend volgens OSLO Organisatie: veranderingsgebeurtenissen (oprichting, fusie, splitsing, vervanging, stopzetting). |
| vestigingseenheid | `vestigingseenheden (AdresseerbaarObject)` | nummer, naam, adres | AdresseerbaarObject | | |
| btw-activiteit | `BTW-activiteiten` | nummer, naam, adres | | | Is dit een activiteit (NACE-code) of een btw-eenheid? De attributen zijn die van een vestigingseenheid. |
| overname | `overnames en dochterbedrijven` | start, eind, type relatie | | | Welke types relatie zijn er? |
| dochterbedrijf | idem | idem | | | |
| vergunning | `Vergunningen` | klasse, vergunde toestand, toestandsdatum, start, eind, wijziging, vergunninghouder (met start en eind), exploitant | | | |
| vergunningsklasse | *klasse 1/2/3* | waarde van een vergunning; gekoppeld aan de inrichting | | | Is dit de klasse van de vergunning of van de inrichting? |
| vergunde toestand | `VergundeToestand`; waarden *vergund / tijdelijk ingetrokken / verlopen / ingetrokken* | voorwerp (locatie), toestandsdatum | VergundeToestand (AP Omgevingsvergunning) | | |
| vergunninghouder | relatie bij vergunning | start en eind | | | |
| exploitant | relatie bij vergunning | — | | in de thesaurus (DABM, art. 5.1.1, 4°) | Verschil met de vergunninghouder? |
| ingedeelde inrichting of activiteit | `IIOA`; afkorting *IIOA* | inrichtingsnummer, indeling, Seveso-status | | in de thesaurus (DABM, art. 5.1.1, 8°) | |
| Seveso-inrichting | *seveso: hogedrempel / lagedrempel* | attribuut van de IIOA | | | |
| hogedrempelinrichting | waarde *hogedrempel* | | | | |
| lagedrempelinrichting | waarde *lagedrempel* | | | | |
| rubriek | `rubrieken` | rubrieknummer, start, in gebruik (datum) | VLAREM-rubriek | | |
| installatie | `installaties` | GPBV-installatie J/N, status *actief / slapend / niet-actief*, omschrijving; hoort bij een IIOA | | | |
| terreinobject | `terreinobjecten` | dezelfde attributen als installatie | | | Wat onderscheidt een terreinobject van een installatie? |
| bijzonder terreinobject | label in de zone *emissies* | — | | | |
| GPBV-installatie | *GPBV-installatie J/N* | attribuut van installatie | | in de thesaurus (DABM, art. 5.1.1, 6°) | (GPBV: geïntegreerde preventie en bestrijding van verontreiniging) |
| voorwaarde | `voorwaarden` | algemene voorwaarden, specifieke voorwaarden, omschrijving; hoort bij een vergunning | | | |
| algemene voorwaarde | waarde | | | | Synoniem van *sectorale voorwaarde*? |
| sectorale voorwaarde | in `voorwaarden / gebruikseisen / advies`: *sectorale voorwaarden ~ algemene gebruikseisen* | | | | |
| bijzondere voorwaarde | *specifieke voorwaarden ~ bijzondere gebruikseisen* | | | | Synoniem van *specifieke voorwaarde*? |
| gebruikseis | `voorwaarden / gebruikseisen / advies` | algemene en bijzondere gebruikseisen | | | Bij erkenningen: is een gebruikseis de tegenhanger van een voorwaarde bij een vergunning? |
| advies | idem | — | | | |
| erkenning | `erkenningen (toelating)`; synoniem *toelating* | erkenningsnummer, regelgeving (*VLAREL / VLAREMA / Europese richtlijn*), type, rubriek, uitgegeven door, eerste of volgend gebruik, start, eind | | | Notitie: inclusief inzamelregistratie en grondstoffenverklaring. |
| discipline | `disciplines / activiteiten / categorie / klassen` | geen attributen; staat bij de erkenningen | | | Wat is het verschil tussen discipline, activiteit, categorie en klasse van een erkenning? |
| autorisatie (REACH) | `Authorisaties (REACH)` | stof (bijlage XIV), status *expired / withdrawn / valid*, upstream/downstream, start, eind | | | |
| aanwezigheid van een stof (REACH) | `aanwezigheid stof (REACH)` | restrictie / autorisatie / intermediair, stof (bijlage XIV of XVII), datum, voorwaarden | | | |
| risicoklasse | `risicoklasse` | relaties met de labels *RIE* (naar GPBV-installatie), *seveso* (naar vergunningsklasse) en *ander* (naar rechtspersoon) | | | Wordt de risicoklasse berekend uit deze gegevens? Hoe? |
| kadastraal perceel | `KadastraalPatrimoniumperceel (Object)`, `KadastraalPlanperceel` | kadasternummer, datum bijwerking, geometrie | Object | | Moet de business het onderscheid tussen patrimonium- en planperceel maken? |
| locatie | `locatie (OSLO-Adres::Adres)`, `locatie (duplicaat)` | punt, vector; bij IIOA, vestigingseenheid en installatie | Adres | | Is locatie een adres, een punt of een vlak? |
| ruimtelijke eenheid | `RuimtelijkeEenheid` | dimensie, geldigheidsperiode, geometrie, identificator, landgebruik, niveau, oppervlakte, type | | | Businessterm of overgenomen uit een OSLO-model? |

## 3. Emissies en staalname

De blauwe zone.

| Voorkeursterm | Synoniemen / in het schema | Wat het schema zegt | Modelhint | Definitie | Vraag |
|---|---|---|---|---|---|
| emissiepunt | `emissiepunten` | type *lucht / water / afval*, X,Y-coördinaat | (RIEPR) | | |
| lozingsnorm | `lozingsnormen` | geen attributen | | | |
| analyseopdracht | `analyse-opdracht` | parameters, staalnummer, recipiënt, labo; hoort bij een emissiepunt | | | |
| staal | *staalnummer* | attribuut van analyseopdracht | | | |
| recipiënt | attribuut | | | | |
| labo | attribuut | | | | |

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
| overige | informatie van gemeente, ANB, politie en intercommunale (niet-gestructureerd); Vastgoedinformatieplatform (VIP) |

*Gewestplan*, *RUP*, *vogelrichtlijngebied* en *overstromingsgebied* kunnen toch begrippen worden
als een vastgesteld feit of een aanleiding ernaar verwijst.

## 5. Vragen aan de business, samengevat

1. Definities voor alle begrippen hierboven: uit welke bron (regelgeving, interne handleiding,
   workshop)?
2. *Vastgesteld feit* en *vaststelling*: synoniemen?
3. *Toezichthouder* en *inspecteur*: synoniemen?
4. *Inspectiedossier* en *stamdossier*: hoe verhouden ze zich?
5. *Installatie* en *terreinobject*: wat is het verschil?
6. *Vergunninghouder* en *exploitant*: wat is het verschil?
7. Welke soorten *instrument*, *maatregel*, *hoedanigheid*, *belanghebbende* en *beslissing van het
   parket* zijn er?
8. Waar staat *VHP* voor?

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

Niet opgenomen uit art. 2 van het Kaderdecreet: definities zonder band met het domeinmodel
(algemene verordening gegevensbescherming, beveiligde zending, elektronisch aangetekende zending,
Handhavingscollege, vervoermiddel, Vlaamse overheid, Vlaamse Toezichtcommissie).

Bredere en verwante begrippen volgen alleen uit de tekst van de definities: *inbreuk*, *misdrijf* en
*normschending* zijn "gedragingen" (enger dan *gedraging*); *beveiligingsmaatregelen* omvatten
*inperkende maatregelen*.

### Nieuwe vragen aan de business

1. *Herstelactie* (type van maatregel in het domeinmodel): is dat een *publieke herstelmaatregel*?
2. *Dwangsom*: het Kaderdecreet definieert de dwangsom niet, maar verbindt ze aan een bestuurlijk
   herstelbevel en een herstelschikking (art. 52 en 60). Is een dwangsom in het domeinmodel een
   soort maatregel, of hoort ze bij de herstelbeslissing?
3. *Dreigende schending* (waarde van een vastgesteld feit): het Kaderdecreet spreekt van "dreigende
   normschendingen, inbreuken of misdrijven" (art. 10) en kent ook de *normschending*, die in de
   waardelijst ontbreekt. Moet *normschending* erbij?
4. *Controle* in het domeinmodel en *toezicht* in het Kaderdecreet: is een controle één handeling
   van toezicht?
5. *Installatie* in het domeinmodel en *inrichting* in het DABM: hoe verhouden ze zich? Een
   lezing uit de bronnen, te bevestigen of te corrigeren:
   - het DABM noemt installaties als één soort inrichting: *inrichtingen* zijn "de bedrijven,
     werkplaatsen, opslagplaatsen, installaties, machines en toestellen, als omschreven in de
     indelingslijst" (art. 5.1.1, 9°). Een installatie is dan een inrichting zodra de
     indelingslijst ze omschrijft, en *installatie* is enger dan *inrichting*;
   - de *ingedeelde inrichting of activiteit* is het samenhangend technisch geheel op één locatie
     (art. 5.1.1, 8°); in het domeinmodel hoort een installatie bij een IIOA;
   - RIEPR definieert `riepr:Installatie` als "infrastructuur of een verzameling van infrastructuur
     op een bepaalde locatie die een specifieke functie vervult" en hangt de rubriek niet aan de
     installatie maar aan het proces (`riepr:rubriek`, domein `riepr:Proces`).

   Wat is een *terreinobject* (zelfde attributen als installatie in het domeinmodel)? Geen van de
   bronnen vermeldt het.
6. Instrumenten: het Kaderdecreet noemt *raadgeving*, *waarschuwing*, *proces-verbaal*, *verslag van
   vaststelling*, *controleverslag* en *administratief verslag* (art. 4, 9 en 10), zonder ze te
   definiëren. Zijn dat de instrumenten uit het domeinmodel?
7. **Waarvoor wordt een vergunning verleend: voor een activiteit, of voor een installatie of
   inrichting?** Het AP Omgevingsvergunning kent geen installatie of inrichting: het voorwerp van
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
