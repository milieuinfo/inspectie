# Afstemming met het Vlaams Handhavingsplatform

De inspectie-applicatie geeft vastgestelde feiten en maatregelen/herstel door aan het Vlaams
Handhavingsplatform (VHP). Dit werkdocument legt vast waar ons model het VHP moet volgen en waar
niet, zodat we geen termen uitvinden die het VHP al heeft, elk veld dat we moeten doorgeven ook
langs onze kant voorzien, en toch onze eigen werkprocessen bouwen.

**Eigen werkprocessen, afgestemd op de API van het VHP** (04/12/2026). De applicatie volgt de
werkprocessen van onze inspectie, niet die van het VHP. De processen die het VHP beschrijft, zijn
niet afgestemd op de dagelijkse werking van onze inspectie: we nemen ze niet zomaar over.

- **De API-specificatie is bindend.** Wat we doorgeven, gebruikt de termen en codelijsten van het
  VHP, en elk verplicht veld moet uit ons model te halen zijn.
- **De documentatie op Confluence is uitleg.** Ze toont hoe het VHP werkt en wat het met onze
  gegevens doet. We gebruiken ze om de API juist te begrijpen en om definities te onderbouwen, niet
  als ontwerp voor onze processen.
- **Sommige functies voert de applicatie zelf uit, op onze manier**, ook als het VHP er een proces
  voor beschrijft: bv. een stuk opmaken, of per ontvanger opvolgen of een kennisgeving gelukt is.
- **Wat alleen het VHP beheert en wij niet aanleveren** (zone 3 hieronder), bouwen we niet na.

Een begrip van het VHP in de thesaurus betekent dus dat we de term en de betekenis volgen, niet dat
we het proces van het VHP overnemen.

Bronnen:

- de API-specificatie, release R115 ([`bronnen/vhp/`](bronnen/vhp/README.md)), met de verplichte
  velden per payload in de [veldenlijst](bronnen/vhp/velden.md) en de codelijsten als SKOS in
  [`vhp.ttl`](../src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/vhp/vhp.ttl);
- de publieke documentatie van het VHP op
  [Confluence](https://vo-ajh.atlassian.net/wiki/spaces/VH), ter uitleg.

## Het principe: drie zones

```mermaid
flowchart LR
    subgraph EIGEN["Eigen processen: vrij"]
        A1["aanleiding<br/>(klacht, melding, incident)"]
        A2["controle, taak,<br/>inspectietype, actiepunt"]
        A3["waarnemingen,<br/>meetresultaten"]
        A4["exploitatie, installatie,<br/>vergunning"]
    end
    subgraph GRENS["Grens: VHP-termen en -codelijsten"]
        G1["handhavingsdossier,<br/>vastgesteld feit"]
        G2["belanghebbende, locatie,<br/>rechtsbrononderdeel, stuk"]
        G3["maatregelendossier, publieke schade,<br/>beslissing, vervolgstap, hersteldossier"]
    end
    subgraph VHP["VHP-domein: enkel verwijzen"]
        V1["handhavingsbeslissing,<br/>sanctiedossier"]
        V2["kennisgeving,<br/>recidive, notificatie"]
    end
    EIGEN --> GRENS --> VHP
    style EIGEN fill:#b0d9e7,stroke:#2E5C8A,color:#000
    style GRENS fill:#f8e1ad,stroke:#2E5C8A,color:#000
    style VHP fill:#e7a3be,stroke:#2E5C8A,color:#000
    style A1 fill:#60c4e4,stroke:#2E5C8A,color:#000
    style A2 fill:#60c4e4,stroke:#2E5C8A,color:#000
    style A3 fill:#60c4e4,stroke:#2E5C8A,color:#000
    style A4 fill:#60c4e4,stroke:#2E5C8A,color:#000
    style G1 fill:#f8b622,stroke:#2E5C8A,color:#000
    style G2 fill:#f8b622,stroke:#2E5C8A,color:#000
    style G3 fill:#f8b622,stroke:#2E5C8A,color:#000
    style V1 fill:#e54b89,stroke:#2E5C8A,color:#fff
    style V2 fill:#e54b89,stroke:#2E5C8A,color:#fff
```

1. **Eigen processen: vrij.** Wat het VHP niet kent, modelleren we naar onze eigen noden: de
   aanleiding, de controle, de taak, het inspectietype, het actiepunt, de waarnemingen en de context
   van exploitatie, installatie en vergunning. Hier is geen afstemming nodig.
2. **Grens: het VHP volgen.** Wat we doorgeven, krijgt de term en de codelijst van het VHP, tenzij
   de business een gemotiveerde reden heeft om af te wijken (dan gaat het naar het beslisdocument).
   Elk verplicht veld van een payload moet uit ons model te halen zijn.
3. **VHP-domein: enkel verwijzen.** Wat het VHP beheert en wij niet aanleveren, bouwen we niet na:
   we bewaren de identificator van het VHP (een UUID) en lezen de rest op wanneer nodig.

Beide gebruiken het Kaderdecreet Vlaamse Handhaving als bron. Waar de thesaurus een definitie uit
het Kaderdecreet heeft, is de term dus al die van het VHP; de verschillen zitten in de termen uit de
business-analyse ([begrippenvoorstel](thesaurus-voorstel.md)).

## Status

| Status | Betekenis |
|---|---|
| **gelijk** | zelfde begrip, zelfde term |
| **andere naam** | zelfde begrip, andere term: de VHP-term wordt voorkeursterm, de onze een synoniem |
| **verschil** | het begrip of de waardelijst verschilt: te beslissen |
| **ontbreekt bij ons** | het VHP vraagt iets dat de business-analyse (nog) niet heeft |
| **enkel bij ons** | eigen proces, niet in het VHP |
| **VHP-domein** | niet aanleveren, enkel de VHP-identificator bewaren |

## 1. Vaststellingen

| VHP | Verplicht in het VHP | Thesaurus of begrippenvoorstel | Status | Vraag of gevolg |
|---|---|---|---|---|
| handhavingsdossier (`PostHandhavingsdossierDto`) | niets; `internNummerInspectiedienst`, `dossierverantwoordelijke` optioneel | handhavingsdossier (thesaurus; *inspectiedossier* in het domeinmodel) | **beslist** | ~~Is één inspectiedossier één handhavingsdossier?~~ **Beslist (03/12/2026)**: ja, één op één. één inspectiedossier per aanvankelijk pv of verslag van vaststelling, met zijn navolgende stukken; het begint met dat aanvankelijk stuk en eindigt wanneer de vastgestelde feiten erin afgehandeld zijn (herstel nagegaan, definitieve beslissing of sepot). Nieuwe feiten, ook bij een opvolgende controle, openen altijd een nieuw dossier; de opvolging van oudere feiten gaat met een navolgend stuk naar het oude dossier. Zo blijft een handhavingsdossier klein, ook als een bedrijf jaren wordt opgevolgd. De regel uit het domeinmodel dat een inspectiedossier pas bestaat met minstens één aanleiding vervalt: aanleiding, taak, controle en controleverslag hangen aan het stamdossier, dat de lange opvolging van de exploitant draagt. Een controle zonder schending krijgt geen dossier. Ons dossiernummer wordt `internNummerInspectiedienst`. ~~Open: een eigen begrip *inspectiedossier*, of de VHP-term *handhavingsdossier* volgen?~~ Beslist (03/12/2026): de VHP-term volgen; *handhavingsdossier* staat in de thesaurus, met *inspectiedossier* als verborgen label. |
| vastgesteld feit (`VastgesteldFeitDto`) | `omschrijving`, `soort`, `datumVaststelling` (datum, geen tijdstip) | vastgesteld feit (thesaurus) | **gelijk** | Het oordeel van de toezichthouder; de vaststellingen waarop het steunt, gaan niet naar het VHP (thesaurus, 02/12/2026). De *titel* uit het voorstel bestaat niet in het VHP. De datum is een datum: ons tijdstip van vaststelling wordt bij het doorgeven afgerond. |
| soort van een vastgesteld feit (`VastgesteldFeitSoortEnum`) | ja | inbreuk, misdrijf, normschending, dreigende schending (thesaurus) | **beslist** | Inbreuk, misdrijf en normschending volgen het VHP. *Dreigende schending* is een eigen soort, doorgegeven als *controle geen schending* (`skos:broadMatch`). *Naleving* is geen vastgesteld feit: een controle zonder schending blijft in het controleverslag en gaat niet naar het VHP (02/12/2026). |
| betrokkenen bij een feit (padsegmenten van `/vastgestelde-feiten/{id}/…`) | per rol een `belanghebbendeId` | belanghebbende, hoedanigheid (voorstel) | **verschil** | Het VHP kent als rollen *vermoedelijke overtreder, inspectiedienst, beboetingsinstantie, parket, herstelinstantie* en *andere belanghebbende* (met een vrije `hoedanigheid`). Bij ons hangt een belanghebbende aan een vergunning (exploitant, vergunninghouder, eigenaar …). **Beslist (02/12/2026)**: *belanghebbende* in de VHP-betekenis, elke betrokken persoon of organisatie; de rollen bij een vergunning (exploitant, vergunninghouder, eigenaar, klager) worden hoedanigheden. *Vermoedelijke overtreder* staat in de thesaurus, gelijk aan de VHP-rol (`skos:exactMatch`); *overtreder* apart, met een definitie afgeleid uit het Kaderdecreet, art. 47 (03/12/2026). De vrije `hoedanigheid` van een andere belanghebbende wordt bij ons een lijst van hoedanigheden (aannemer, architect, bedrijfsleider, …; thesaurus, 02/12/2026); bij doorgifte gaat het label als tekst mee. **Beslist (03/12/2026)**: *hoedanigheid* is de rol van een belanghebbende, in twee lagen: de VHP-rollen (*parket* en *andere belanghebbende* nu ook in de thesaurus, `exactMatch`) en, voor een andere belanghebbende, een vaste lijst (eigenaar, houder van een recht op het goed, opdrachtgever, aannemer, architect, bedrijfsleider, burgerrechtelijk aansprakelijke onderneming, klager, exploitant, vergunninghouder, andere). Het VHP aanvaardt de hoedanigheid alleen bij een andere belanghebbende, als tekst van max. 100 tekens (Confluence, post PubliekeSchadeAndereBelanghebbende); bij een publieke schade zijn alleen vermoedelijke overtreder, parket en andere belanghebbende mogelijk. Parketten kiezen we uit de vaste VHP-lijst. |
| belanghebbende (`PostBelanghebbendeDto`) | één van: natuurlijk persoon (INSZ of naam + andere identificatienummers), rechtspersoon (ondernemingsnummer), overheidsdienst (`ovoCode`) | natuurlijke persoon, rechtspersoon, publieke organisatie (voorstel) | **gelijk** | Een publieke organisatie heeft in ons model een OVO-code nodig. Voor buitenlandse personen: paspoort-, identiteitskaart- of rijbewijsnummer; voor buitenlandse ondernemingen: buitenlands btw-nummer of VOP-nummer. |
| inspectiedienst als betrokkene | `ovoCode` | Vlaamse inspectiedienst (thesaurus) | **gelijk** | |
| toezichthouder | — | toezichthouder, met synoniem inspecteur (thesaurus) | **enkel bij ons** | Het VHP kent enkel een `dossierverantwoordelijke` (vrije tekst) en de `organisatie` van een stuk. |
| locatie (`PostLocatieDto`) | één van: gebouw, gebouweenheid, perceel, adres (elk met een `objectId` uit het basisregister); adres zonder structuur (NIS-code, straat, huisnummer, postcode); niet gespecificeerd (NIS-code, optioneel capakey, punt, begrenzing) | locatie (punt, vector), kadastraal perceel (voorstel) | **verschil** | Het VHP wil **identificatoren uit de basisregisters** (Adressenregister, Gebouwenregister, capakey). Een punt of vlak alleen past enkel in *niet gespecificeerd*. Ons model moet de identificator bewaren, niet alleen de geometrie. **Beslist (03/12/2026)**: de registratie in het VHP is leidend (§5, vraag 8). *Kadastraal perceel* staat in de thesaurus als het planperceel, met capakey; *locatie* met de VHP-betekenis: de plaats, aangeduid met een identificator of niet gespecificeerd (03/12/2026). |
| rechtsbrononderdeel (`PostRechtsbrononderdeelDto`) | `referentieVlaamseCodexDocument`, `referentieVlaamseCodexArtikel` (nummers in de Vlaamse Codex) | rechtsbrononderdeel (voorstel: regelgeving, rubrieknummer, artikel) | **verschil** | Wij verwijzen naar regelgeving met de ELI, het VHP met de nummers van de Vlaamse Codex. Ons model bewaart beide (de bronnen in `bronnen/regelgeving/` zijn al Codex-documenten 1002838 en 1038742). Het rubrieknummer (VLAREM) heeft geen plaats in het VHP. **Beslist (03/12/2026)**: *rechtsbrononderdeel* staat in de thesaurus met de VHP-betekenis. De *aard van de wetgeving* uit het domeinmodel is het optionele veld `typeDocument` (codelijst `TypeWetgevingDocumentEnum`); de concrete regeling (VLAREM II, VLAREL, …) is het Codex-document. |
| stuk (`PostStukMetadataDtoV4`) | `soort`, `typeBestuursdocument`, `inhoud`; optioneel `bewijsVaststelling`, `taal`, `internNummer`, `organisatie`, `politie` | stuk, bestuursdocument (thesaurus) | **beslist** | *Instrument* was een bedachte term van de business; de thesaurus gebruikt sinds 02/12/2026 *bestuursdocument* in de betekenis van het VHP. `TypeBestuursdocumentEnumV3` geeft 42 types (verslag van vaststelling, proces-verbaal, controleverslag, waarschuwing, schriftelijke raadgeving, aanmaning, …), ook stukken van het gerecht, het parket en derden, die toezichthouders en herstelinstanties opladen. Die lijst overnemen, geen eigen lijst. `soort`: intern (met of zonder eID ondertekend), interne bijlage of extern. **Beslist (03/12/2026)**: de *inhoud* en *omschrijving* van een stuk uit het domeinmodel worden één veld *inhoud*, het verplichte `metadata.inhoud` van het VHP. **Beslist (03/12/2026)**: bijna elk type zal in de praktijk gebruikt worden. Het opmaken, het opladen in het VHP en de kennisgeving van een bestuursdocument zijn elk een activiteit. De kennisgeving zelf is VHP-domein: ze loopt via de kennisgeving-module (Magda Documentendienst); wij bewaren de VHP-identificator van de kennisgeving en kunnen per ontvanger (belanghebbende) het ontvangstbewijs downloaden (`/aansluiter/v1/kennisgevingen/{kennisgevingId}/ontvangers/{belanghebbendeId}/download-ontvangstbewijs`). **Beslist (03/12/2026)**: de applicatie volgt per ontvanger of de kennisgeving gelukt is. Een geslaagde kennisgeving kan een termijn doen lopen; een mislukte vraagt actie van een gebruiker (bv. een ander adres, opnieuw versturen). Wat het VHP daarvoor geeft (`GetKennisgevingDto`, per belanghebbende `GetKennisgevingBelanghebbendeDto`): `belanghebbendeStatus` (in behandeling, geslaagd, gefaald), `status` van de bezorging (`TO_SEND`, `SENT`, `FAILED_WITH_FUNCTIONAL_ERROR`, `FAILED_WITH_TECHNICAL_ERROR`) met `redenenKennisgevingFunctioneelGefaald` (o.a. adres onvolledig of onbekend, fout bij de Magda Documentendienst, te veel of te grote stukken), `bezorgingSoort` (eBox, papier of beide), `tijdstipKennisgevingVerstuurd`, `datumOntvangstbevestiging`, `tijdstipEersteRaadplegingDocuboxBericht`, de eBox-status (gelezen, vervaldatum) en de papieren status met de bpost-status (`ANNOUNCED`, `ON_THE_WAY`, `DELIVERY_FAILED`, `DELIVERED`, `RETURNED`) en `tijdstipAfgeleverd`. Een mislukte kennisgeving meldt de notificatie-module ook als `KENNISGEVING_GEFAALD`. Welk tijdstip een termijn doet lopen, volgt de regelgeving: kennisgevingen die het aanvangspunt van een vervaltermijn vormen, gebeuren met een beveiligde zending; een aangetekende brief wordt geacht ontvangen te zijn op de derde werkdag na de afgifte bij de post, en de termijn loopt vanaf de dag erna (Kaderdecreet, art. 7). |
| type proces-verbaal (`TypePvEnum`) | in `bewijsVaststelling` | aanvankelijke / opvolgende controle (voorstel) | **verschil** | In het VHP is *aanvankelijk / navolgend* een eigenschap van het **pv**, in het voorstel de *chronologie* van een **controle** en een actiepunt. ~~Hangen ze samen (een aanvankelijk pv na een aanvankelijke controle)?~~ **Beslist (03/12/2026)**: aanvankelijk / navolgend is een eigenschap van het pv en het verslag van vaststelling, niet van de controle; we volgen `TypePvEnum` en geven het correct door. Ook de chronologie van een actiepunt vervalt: dat een actiepunt op een eerder volgt, zegt de verwijzing naar dat actiepunt (03/12/2026). Nieuwe feiten komen altijd in een aanvankelijk pv of verslag van vaststelling; een navolgend pv of verslag bevat alleen aanvullende inlichtingen over eerder vastgestelde feiten, nooit nieuwe feiten. ~~Open: wanneer is een pv *navolgend besloten communicatie OM*?~~ Beantwoord (03/12/2026, VHP-documentatie op Confluence, [FAQ - gebruik van het VHP](https://vo-ajh.atlassian.net/wiki/spaces/VH/pages/19792199/FAQ+-+gebruik+van+het+VHP) en [Hoe registreer ik een PV of VvV correct](https://vo-ajh.atlassian.net/wiki/spaces/VH/pages/1651867652)): een uitzonderlijk type, sinds eind januari 2024, voor een pv of verslag van vaststelling waarvan de inhoud echt vertrouwelijk moet blijven, bv. als een functiehouder met toegang tot de handhavingsbibliotheek zelf vermoedelijke overtreder is. Zo'n stuk is niet zichtbaar voor anderen in de handhavingsbibliotheek en niet in het sanctieregister; het VHP controleert op overmatig gebruik. Verder: het type is verplicht bij elk pv en verslag van vaststelling, ook van een andere organisatie; alleen aanvankelijke tellen mee in de tellingen; een navolgend pv hoort in hetzelfde handhavingsdossier als het aanvankelijke. |
| handhavingsbeslissing (sepot, opsporingsonderzoek, bestuurlijke vervolging, onmiddellijke inning) | — | beslissing van het parket (voorstel) | **VHP-domein** | Het parket of de beboetingsinstantie legt de beslissing vast; wij lezen ze op (notificatie *stuk toegevoegd aan handhavingsbeslissing*). De waarden van het voorstel (*seponering, vervolging …*) zijn die van het VHP. Beslist (02/12/2026): *handhavingsbeslissing* in de thesaurus, met *beslissing van het parket* als synoniem en de VHP-soorten; we bewaren alleen de VHP-identificator. Bijgesteld (03/12/2026): *beslissing van het parket* is een verborgen label, geen synoniem. In de meeste gevallen beslist de beboetingsinstantie (Kaderdecreet, art. 38). De *onmiddellijke inning* kan een gemachtigde toezichthouder ter plaatse beslissen (art. 87): dat is de enige soort die onze eigen toezichthouders zouden vastleggen, maar ze valt voorlopig buiten scope, omdat het in de praktijk niet gebeurt. |
| historiek van schendingen | — | historiek van schendingen (voorstel) | **VHP-domein** | De recidive-module zoekt eerdere vastgestelde en vervolgde feiten op belanghebbende (INSZ, ondernemingsnummer, OVO-code) én op **locatie (capakey, adres)**. Geen eigen historiek bijhouden, wel opzoeken. **Beslist (03/12/2026)**: geen begrip in de thesaurus; ook *vergunningenregister* niet: de historiek per perceel komt uit de recidive-module op locatie. Het gemeentelijk vergunningenregister (VCRO, art. 5.1.2, §1, 9° en 10°) houdt per kadastraal perceel ook aanmaningen, pv's, verslagen van vaststelling over ruimtelijke ordening en hun gevolg bij, maar dat is een verplichting van de gemeente, geen begrip en geen koppeling voor deze applicatie (§5, vraag 10). Het attribuut *beoordeling* in het domeinmodel vervalt: de business wil alleen een historiek opbouwen, geen eigen beoordeling (03/12/2026). |

## 2. Maatregelen en herstel

De keten in het VHP: vastgestelde feiten → **maatregelendossier** → **publieke schade** →
**beslissing over de publieke schade** (aanmaning, herstelprocedure, herstelschikking,
beveiligingsbeslissing, …) met **vervolgstappen** → bij een herstelprocedure een
**hersteldossier** → **beslissing in het hersteldossier**.

| VHP | Verplicht in het VHP | Thesaurus of begrippenvoorstel | Status | Vraag of gevolg |
|---|---|---|---|---|
| maatregelendossier (`PostMaatregelendossierDto`) | `vastgesteldFeitIds` | maatregelendossier (thesaurus) | **gelijk** | Groepeert de publieke schade die voortvloeit uit vastgestelde feiten, met de beslissingen daarover (behalve het gevolg van de herstelprocedure). **Beslist (03/12/2026)**: de VHP-term volgen; nul, één of meer per handhavingsdossier, aangemaakt wanneer publieke schade wordt vastgesteld. Het begrip staat in de thesaurus met de VHP-definitie (03/12/2026). |
| publieke schade (`PostPubliekeSchadeDto`) | `maatregelendossierId`, `omschrijving`, `rechtstreekseImpactOnroerendeGoederen`, `datumVaststelling` | publieke schade (thesaurus) | **gelijk** | Het begrip staat er. **Beslist (03/12/2026)**: *rechtstreekse impact op onroerende goederen* (ja/nee) is een eigenschap van de publieke schade, geen eigen begrip; de criteria staan in het Kaderdecreet, art. 85, §1 (werken of een aan het goed verbonden activiteit die vergunnings- of toelatingsplichtig zijn, of het gedogen van een aan het goed verbonden onregelmatigheid), met als gevolg overschrijving en informatie aan notaris en vastgoedmakelaar (art. 83). Bij *ja* is `impactSpecifiekeGebouweenheid` verplicht (Release 94), en dan een locatie van het soort gebouweenheid ([FAQ - maatregelen](https://vo-ajh.atlassian.net/wiki/spaces/VH/pages/919797765)). ~~Wie stelt het vast: de toezichthouder?~~ Wie de publieke schade vaststelt en opneemt: de toezichthouder, of de herstelinstantie na overdracht; de wet wijst niemand aan. Uitleg in de scopeNote van *publieke schade* |
| beslissing over publieke schade (`PostPubliekeSchadeBeslissingDtoV2`, 11 soorten) | per soort: publieke schade, adressanten, datum, stuk; vaak `bestuursdwang`, `dwangsom` | maatregel (voorstel); bestuurlijke beveiligingsbeslissing, herstelschikking (thesaurus) | **verschil** | Het voorstel had een *maatregel* met type *herstelactie / dwangsom*; *herstelactie* was een verzamelterm van de business voor alles binnen een maatregelendossier en vervalt (02/12/2026): de VHP-termen worden gevolgd. In het VHP is de dwangsom geen soort maatregel maar een **eigenschap van een beslissing** (`dwangsom.aanwezig`), en de maatregelen zelf zijn soorten (`SoortMaatregelEnum`: feitelijk herstel volledig, gelijkwaardig of gedeeltelijk, financieel herstel, inperkend, andere). |
| adressanten | `adressantIds` | — | **ontbreekt bij ons** | De belanghebbenden tot wie een beslissing gericht is. |
| uitvoeringstermijn | `einddatum` (optioneel) | uitvoeringstermijn van maatregel en actiepunt (voorstel) | **andere naam** | |
| vervolgstap (`SoortVervolgstapEnum`) | `soortVervolgstap`, `datum` | actiepunt, opvolging (voorstel) | **verschil** | VHP: een document dat aan een bestaande beslissing over publieke schade of in een hersteldossier wordt toegevoegd ([Proces - Vervolgstappen](https://vo-ajh.atlassian.net/wiki/spaces/VH/pages/736231458)); soorten: beroep aangetekend (administratief, gerechtelijk), melding van uitvoering, attest van uitvoering of doorhaling, attest van niet-uitvoering, opheffing of hervorming, bekrachtiging, overeenkomst verlenging termijn. Een actiepunt is een opdracht met een termijn, geen document. **Beslist (03/12/2026)**: het actiepunt blijft een eigen proces; het afsluiten ervan kan een vervolgstap opleveren (zie §5, vraag 7). *Attest van uitvoering* staat in de thesaurus (Kaderdecreet, art. 72), met een `skos:broadMatch` naar de VHP-waarde *attest van uitvoering of doorhaling* (03/12/2026). |
| uitvoerbaar waarmerken | `stukId`, `datumUitvoerbaarGewaarmerkt` | — | **ontbreekt bij ons** | |
| hersteldossier (`PostHersteldossierDtoV2`) | `herstelprocedureId`, `adressantId`, `stukIds` | hersteldossier (thesaurus) | **gelijk** | Bestaat pas na een beslissing *herstelprocedure* over de publieke schade. |
| beslissing in het hersteldossier (`PostHersteldossierBeslissingDto`) | `type` (herstelbevel, bestuursdwang, geen maatregelen), `beslissingsinstantie`, `datumBeslissing`, `dwangsom`, `stukId` | bestuurlijke herstelbeslissing (thesaurus) | **andere naam** | |

## 3. Enkel bij ons

Niet in het VHP en dus vrij te modelleren: **aanleiding** (proactief, reactief; klacht, melding,
incident, geplande controle), **controle** (administratief, terrein, nakijken van de zelfcontrole van de exploitant), **taak**,
**inspectietype**, **actiepunt** (het afsluiten ervan kan een vervolgstap opleveren, §5, vraag 7), **toezichthouder** met zijn
hoedanigheid, de **waarnemingen** en meetresultaten (SSN/SOSA), en de context: exploitant,
exploitatie, IIOA, installatie, vergunning, voorwaarde, erkenning, rubriek.

## 4. Gevolgen voor het modelleren

Voor de datavoorbeelden:

- **Identificatoren van het VHP** (handhavingsdossier, vastgesteld feit, belanghebbende, stuk,
  maatregelendossier, publieke schade, hersteldossier) als `adms:Identifier` met het VHP als
  `adms:schemaAgency`: zo is elke resource aan de grens terug te vinden in het VHP.
- **Waarden aan de grens** met `dct:type` naar een begrip uit `vhp.ttl` (R18), niet naar een eigen
  lijst met dezelfde inhoud.
- **Belanghebbenden** met INSZ, ondernemingsnummer of OVO-code; **locaties** met de identificator uit
  het basisregister naast de geometrie; **rechtsgrond** met de ELI én de Codex-nummers.
- **Elk voorbeeld met een vaststelling of een maatregel toont dat de payload kan**: in de bespreking
  (§6) een subsectie *Doorgifte aan het VHP* die per verplicht veld zegt uit welke triple het komt,
  of dat het ontbreekt.

Voor de ontologie (fase 2): de grens wordt een apart profiel naast `inspectie.ttl`, met restricties
enkel op wat naar het VHP gaat. Zo bewaakt de gegenereerde SHACL de doorgifte zonder onze eigen
processen te verstrengen.

## 5. Te beslissen

Naar het beslisdocument, voor de business:

1. ~~Is het inspectiedossier een handhavingsdossier (één op één), en wat is het maatregelendossier bij ons?~~
   Beslist (03/12/2026): één op één. één inspectiedossier per aanvankelijk pv of verslag van vaststelling, met zijn navolgende stukken; het begint met dat aanvankelijk stuk en eindigt wanneer de vastgestelde feiten erin afgehandeld zijn (herstel nagegaan, definitieve beslissing of sepot). Nieuwe feiten, ook bij een opvolgende controle, openen altijd een nieuw dossier; de opvolging van oudere feiten gaat met een navolgend stuk naar het oude dossier. Zo blijft een handhavingsdossier klein, ook als een bedrijf jaren wordt opgevolgd (zie de rij *handhavingsdossier*). Aanleiding, taak, controle
   en controleverslag hangen aan het stamdossier; een controle zonder schending krijgt geen dossier. Het
   maatregelendossier volgt de VHP-term: nul, één of meer per handhavingsdossier, bij publieke schade;
   *maatregelendossier* staat ook in de thesaurus.
   ~~Open: een eigen begrip *inspectiedossier*, of de VHP-term *handhavingsdossier* volgen?~~ Beslist (03/12/2026): de VHP-term volgen; *handhavingsdossier* staat in de thesaurus, met *inspectiedossier* als verborgen label.
2. ~~Soorten vastgesteld feit: *dreigende schending* behouden (niet in het VHP), *normschending*
   toevoegen, *naleving* = *controle geen schending*? Wordt een controle zonder schending doorgegeven?~~
   Beantwoord (02/12/2026): *normschending* erbij; *dreigende schending* blijft als eigen soort en
   wordt doorgegeven als *controle geen schending*; *naleving* gaat niet naar het VHP (alleen
   controleverslag).
3. ~~*Belanghebbende*: de VHP-betekenis (elke betrokkene) of die van het voorstel (rol bij een
   vergunning)? Eén van beide krijgt een andere voorkeursterm.~~ Beantwoord (02/12/2026): de
   VHP-betekenis; de rollen bij een vergunning worden hoedanigheden van een andere belanghebbende.
4. ~~*Instrument* vervangen door *bestuursdocument* met de typelijst van het VHP?~~ Ja (02/12/2026), met de volledige typelijst.
5. ~~*Aanvankelijk / navolgend*: eigenschap van het pv, van de controle, of van beide?~~ Beslist
   (03/12/2026): van het pv en het verslag van vaststelling, zoals `TypePvEnum`. Nieuwe feiten altijd in
   een aanvankelijk pv of verslag van vaststelling; een navolgend pv of verslag alleen voor aanvullende
   inlichtingen over eerder vastgestelde feiten, nooit voor nieuwe feiten.
6. ~~*Maatregel* en *dwangsom*: de indeling van het VHP overnemen (soort maatregel; dwangsom als
   eigenschap van een beslissing)?~~ Ja (02/12/2026): *herstelactie* vervalt, de dwangsom is een
   eigenschap van een beslissing, en het type van een maatregel volgt `SoortMaatregelEnum`.
7. ~~Welke actiepunten worden een vervolgstap in het VHP?~~ **Beslist (03/12/2026):** geen actiepunt
   *is* een vervolgstap. Een actiepunt is een opdracht met een termijn; een vervolgstap is een document
   bij een beslissing in het VHP. Het afsluiten van een actiepunt levert een vervolgstap op als het
   actiepunt volgt uit een bestuursdocument dat in het VHP een beslissing is (aanmaning, herstelschikking,
   beveiligingsbeslissing, bestuurlijke herstelbeslissing, …):

   | Uitkomst van het actiepunt | Vervolgstap | Doorgeven |
   |---|---|---|
   | uitvoering vastgesteld bij controle | attest van uitvoering of doorhaling | verplicht (VHP; Kaderdecreet, art. 72 en 82, 4°, i) |
   | termijn verlengd in een schriftelijke overeenkomst | overeenkomst verlenging termijn; de uitvoeringstermijn van het actiepunt schuift mee | verplicht (VHP) |
   | de herstelplichtige meldt de uitvoering | melding van uitvoering | optioneel, geen verplichte stap in het proces |
   | uitvoering niet vastgesteld | attest van niet-uitvoering | optioneel, geen verplichte stap in het proces |

   Het Kaderdecreet verplicht de doorgifte van de twee optionele soorten niet. Art. 72 legt de melding
   op aan wie de maatregelen uitvoert, en verplicht de toezichthouder of herstelinstantie de melding te
   controleren en de melder het resultaat mee te delen; alleen het attest van uitvoering is een
   document dat het noemt en dat in het maatregelenregister komt (art. 82, 4°, i). Een *attest van
   niet-uitvoering* kent het Kaderdecreet niet. Actiepunten uit een raadgeving, een controleverslag of
   een interne opvolging blijven intern: er is geen VHP-beslissing om een vervolgstap aan te hangen.
   Beroep, bekrachtiging en opheffing of hervorming komen niet uit een actiepunt; de applicatie
   registreert ze als vervolgstap bij een beslissing die zij heeft doorgegeven. In de praktijk doet de
   business dat zelf; heel uitzonderlijk voegt een andere instantie ze in het VHP toe (03/12/2026).
8. ~~Locatie: altijd een identificator uit het basisregister vragen, of punt/vlak toelaten als
   *niet gespecificeerd*?~~ Beslist (03/12/2026): locaties worden in het VHP geregistreerd en die
   registratie is leidend. De applicatie volgt de soorten locatie en de verplichte velden van
   `PostLocatieDto`: een identificator uit het basisregister waar het VHP die vraagt, en een punt of
   begrenzing alleen als niet-gespecificeerde locatie.
9. Oude VCRO-dossiers (stakingsbevel, last onder dwangsom, minnelijke schikking van vóór 1/4/2026):
   ze blijven in de toepassing met hun oude soort, omdat ze volgens het Kaderdecreet (art. 105, §2,
   en art. 106) verder lopen en uitgevoerd worden volgens de oude regels (03/12/2026). Het VHP kent
   voor die procedures geen soort maatregel of bestuursdocument. Moeten ze naar het VHP, en zo ja
   met welke soort? Of bevat het VHP alleen dossiers onder het Kaderdecreet? **Beslist (03/12/2026):
   voorlopig buiten scope.** De nieuwe applicatie maakt alleen nieuwe dossiers; oude dossiers worden
   niet overgenomen en niet aan het VHP doorgegeven.
10. Historiek per perceel: de recidive-module van het VHP zoekt op locatie (capakey, adres), en
    volstaat voor de historiek (03/12/2026). Twee kanttekeningen: (a) het VHP kent alleen wat erin
    is ingevoerd; feiten van vóór het VHP, zoals oude VCRO-dossiers (vraag 9), staan wel in het
    gemeentelijk vergunningenregister (VCRO, art. 5.1.2, §1, 9° en 10°), niet noodzakelijk in het
    VHP; (b) de gemeente moet aanmaningen, pv's en verslagen van vaststelling over ruimtelijke
    ordening in dat register vermelden. Krijgt ze die gegevens uit het VHP, of moet de applicatie
    ze rechtstreeks doorgeven? **Beslist (03/12/2026):** het vergunningenregister is de
    verantwoordelijkheid van de gemeenten; de applicatie geeft niets rechtstreeks door. Feiten van
    vóór het VHP vallen buiten scope (vraag 9).
