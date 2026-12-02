# Afstemming met het Vlaams Handhavingsplatform

De inspectie-applicatie geeft vaststellingen en maatregelen/herstel door aan het Vlaams
Handhavingsplatform (VHP). Dit werkdocument legt vast waar ons model het VHP moet volgen en waar
niet, zodat we geen termen uitvinden die het VHP al heeft, elk veld dat we moeten doorgeven ook
langs onze kant voorzien, en toch het VHP niet nabouwen.

Bron: de API-specificatie, release R115 ([`bronnen/vhp/`](bronnen/vhp/README.md)); de verplichte
velden per payload staan in de [veldenlijst](bronnen/vhp/velden.md), de codelijsten als SKOS in
[`vhp.ttl`](../src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/vhp/vhp.ttl).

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
| handhavingsdossier (`PostHandhavingsdossierDto`) | niets; `internNummerInspectiedienst`, `dossierverantwoordelijke` optioneel | inspectiedossier (voorstel) | **verschil** | Is één inspectiedossier één handhavingsdossier? Ons dossier bestaat al bij de aanleiding; dat van het VHP pas als er iets door te geven is. Ons dossiernummer wordt `internNummerInspectiedienst`. |
| vastgesteld feit (`VastgesteldFeitDto`) | `omschrijving`, `soort`, `datumVaststelling` (datum, geen tijdstip) | vastgesteld feit (voorstel) | **gelijk** | De *titel* uit het voorstel bestaat niet in het VHP. De datum is een datum: ons tijdstip van vaststelling wordt bij het doorgeven afgerond. |
| soort van een vastgesteld feit (`VastgesteldFeitSoortEnum`) | ja | waarden *naleving / dreigende schending / inbreuk / misdrijf* (voorstel); inbreuk, misdrijf, normschending (thesaurus) | **verschil** | VHP: *inbreuk, misdrijf, normschending, controle geen schending*. *Dreigende schending* bestaat niet in het VHP; *normschending* staat niet in het voorstel. Is *naleving* hetzelfde als *controle geen schending*? Een feit zonder schending doorgeven is mogelijk, maar moet het? |
| betrokkenen bij een feit (padsegmenten van `/vastgestelde-feiten/{id}/…`) | per rol een `belanghebbendeId` | belanghebbende, hoedanigheid (voorstel) | **verschil** | Het VHP kent als rollen *vermoedelijke overtreder, inspectiedienst, beboetingsinstantie, parket, herstelinstantie* en *andere belanghebbende* (met een vrije `hoedanigheid`). Bij ons hangt een belanghebbende aan een vergunning (exploitant, vergunninghouder, eigenaar …). **Zelfde woord, ander begrip**: in het VHP is elke betrokken persoon of organisatie een belanghebbende. *Vermoedelijke overtreder* staat nog niet in de thesaurus. |
| belanghebbende (`PostBelanghebbendeDto`) | één van: natuurlijk persoon (INSZ of naam + andere identificatienummers), rechtspersoon (ondernemingsnummer), overheidsdienst (`ovoCode`) | natuurlijke persoon, rechtspersoon, publieke organisatie (voorstel) | **gelijk** | Een publieke organisatie heeft in ons model een OVO-code nodig. Voor buitenlandse personen: paspoort-, identiteitskaart- of rijbewijsnummer; voor buitenlandse ondernemingen: buitenlands btw-nummer of VOP-nummer. |
| inspectiedienst als betrokkene | `ovoCode` | Vlaamse inspectiedienst (thesaurus) | **gelijk** | |
| toezichthouder | — | toezichthouder, inspecteur (thesaurus, voorstel) | **enkel bij ons** | Het VHP kent enkel een `dossierverantwoordelijke` (vrije tekst) en de `organisatie` van een stuk. |
| locatie (`PostLocatieDto`) | één van: gebouw, gebouweenheid, perceel, adres (elk met een `objectId` uit het basisregister); adres zonder structuur (NIS-code, straat, huisnummer, postcode); niet gespecificeerd (NIS-code, optioneel capakey, punt, begrenzing) | locatie (punt, vector), kadastraal perceel (voorstel) | **verschil** | Het VHP wil **identificatoren uit de basisregisters** (Adressenregister, Gebouwenregister, capakey). Een punt of vlak alleen past enkel in *niet gespecificeerd*. Ons model moet de identificator bewaren, niet alleen de geometrie. |
| rechtsbrononderdeel (`PostRechtsbrononderdeelDto`) | `referentieVlaamseCodexDocument`, `referentieVlaamseCodexArtikel` (nummers in de Vlaamse Codex) | rechtsbrononderdeel (voorstel: regelgeving, rubrieknummer, artikel) | **verschil** | Wij verwijzen naar regelgeving met de ELI, het VHP met de nummers van de Vlaamse Codex. Ons model bewaart beide (de bronnen in `bronnen/regelgeving/` zijn al Codex-documenten 1002838 en 1038742). Het rubrieknummer (VLAREM) heeft geen plaats in het VHP. |
| stuk (`PostStukMetadataDtoV4`) | `soort`, `typeBestuursdocument`, `inhoud`; optioneel `bewijsVaststelling`, `taal`, `internNummer`, `organisatie`, `politie` | stuk, instrument (voorstel) | **andere naam** | Het *instrument* van de business is het **bestuursdocument** van het VHP. Het voorstel vraagt welke instrumenten er zijn: `TypeBestuursdocumentEnumV3` geeft er 42 (verslag van vaststelling, proces-verbaal, controleverslag, waarschuwing, schriftelijke raadgeving, aanmaning, …). Die lijst overnemen in plaats van een eigen lijst te maken. `soort`: intern (met of zonder eID ondertekend), interne bijlage of extern. |
| type proces-verbaal (`TypePvEnum`) | in `bewijsVaststelling` | aanvankelijke / opvolgende controle (voorstel) | **verschil** | In het VHP is *aanvankelijk / navolgend* een eigenschap van het **pv**, in het voorstel de *chronologie* van een **controle** en een actiepunt. Hangen ze samen (een aanvankelijk pv na een aanvankelijke controle)? |
| handhavingsbeslissing (sepot, opsporingsonderzoek, bestuurlijke vervolging, onmiddellijke inning) | — | beslissing van het parket (voorstel) | **VHP-domein** | Het parket of de beboetingsinstantie legt de beslissing vast; wij lezen ze op (notificatie *stuk toegevoegd aan handhavingsbeslissing*). De waarden van het voorstel (*seponering, vervolging …*) zijn die van het VHP. |
| historiek van schendingen | — | historiek van schendingen (voorstel) | **VHP-domein** | De recidive-module zoekt eerdere vastgestelde en vervolgde feiten op belanghebbende (INSZ, ondernemingsnummer, OVO-code) én op **locatie (capakey, adres)**. Geen eigen historiek bijhouden, wel opzoeken. |

## 2. Maatregelen en herstel

De keten in het VHP: vastgestelde feiten → **maatregelendossier** → **publieke schade** →
**beslissing over de publieke schade** (aanmaning, herstelprocedure, herstelschikking,
beveiligingsbeslissing, …) met **vervolgstappen** → bij een herstelprocedure een
**hersteldossier** → **beslissing in het hersteldossier**.

| VHP | Verplicht in het VHP | Thesaurus of begrippenvoorstel | Status | Vraag of gevolg |
|---|---|---|---|---|
| maatregelendossier (`PostMaatregelendossierDto`) | `vastgesteldFeitIds` | — | **ontbreekt bij ons** | Groepeert de vastgestelde feiten waarvoor maatregelen volgen. Is dat bij ons het inspectiedossier, of een apart dossier? |
| publieke schade (`PostPubliekeSchadeDto`) | `maatregelendossierId`, `omschrijving`, `rechtstreekseImpactOnroerendeGoederen`, `datumVaststelling` | publieke schade (thesaurus) | **gelijk** | Het begrip staat er; het veld *rechtstreekse impact op onroerende goederen* (ja/nee) niet. Wie stelt het vast: de toezichthouder? |
| beslissing over publieke schade (`PostPubliekeSchadeBeslissingDtoV2`, 11 soorten) | per soort: publieke schade, adressanten, datum, stuk; vaak `bestuursdwang`, `dwangsom` | maatregel (voorstel); bestuurlijke beveiligingsbeslissing, herstelschikking (thesaurus) | **verschil** | Het voorstel heeft een *maatregel* met type *herstelactie / dwangsom*. In het VHP is de dwangsom geen soort maatregel maar een **eigenschap van een beslissing** (`dwangsom.aanwezig`), en de maatregelen zelf zijn soorten (`SoortMaatregelEnum`: feitelijk herstel volledig, gelijkwaardig of gedeeltelijk, financieel herstel, inperkend, andere). |
| adressanten | `adressantIds` | — | **ontbreekt bij ons** | De belanghebbenden tot wie een beslissing gericht is. |
| uitvoeringstermijn | `einddatum` (optioneel) | uitvoeringstermijn van maatregel en actiepunt (voorstel) | **andere naam** | |
| vervolgstap (`SoortVervolgstapEnum`) | `soortVervolgstap`, `datum` | actiepunt, opvolging (voorstel)? | **verschil** | VHP: beroep aangetekend, melding van uitvoering, attest van (niet-)uitvoering, bekrachtiging, verlenging van de termijn. Een actiepunt van de business is ruimer (een interne opvolging). Welke actiepunten worden een vervolgstap? |
| uitvoerbaar waarmerken | `stukId`, `datumUitvoerbaarGewaarmerkt` | — | **ontbreekt bij ons** | |
| hersteldossier (`PostHersteldossierDtoV2`) | `herstelprocedureId`, `adressantId`, `stukIds` | hersteldossier (thesaurus) | **gelijk** | Bestaat pas na een beslissing *herstelprocedure* over de publieke schade. |
| beslissing in het hersteldossier (`PostHersteldossierBeslissingDto`) | `type` (herstelbevel, bestuursdwang, geen maatregelen), `beslissingsinstantie`, `datumBeslissing`, `dwangsom`, `stukId` | bestuurlijke herstelbeslissing (thesaurus) | **andere naam** | |

## 3. Enkel bij ons

Niet in het VHP en dus vrij te modelleren: **aanleiding** (proactief, reactief; klacht, melding,
incident, geplande controle), **controle** (administratief, terrein, zelfcontrole), **taak**,
**inspectietype**, **actiepunt** (voor zover geen vervolgstap), **toezichthouder** met zijn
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

1. Is het inspectiedossier een handhavingsdossier (één op één), en wat is het maatregelendossier bij ons?
2. Soorten vastgesteld feit: *dreigende schending* behouden (niet in het VHP), *normschending*
   toevoegen, *naleving* = *controle geen schending*? Wordt een controle zonder schending doorgegeven?
3. *Belanghebbende*: de VHP-betekenis (elke betrokkene) of die van het voorstel (rol bij een
   vergunning)? Eén van beide krijgt een andere voorkeursterm.
4. *Instrument* vervangen door *bestuursdocument* met de typelijst van het VHP?
5. *Aanvankelijk / navolgend*: eigenschap van het pv, van de controle, of van beide?
6. *Maatregel* en *dwangsom*: de indeling van het VHP overnemen (soort maatregel; dwangsom als
   eigenschap van een beslissing)?
7. Welke actiepunten worden een vervolgstap in het VHP?
8. Locatie: altijd een identificator uit het basisregister vragen, of punt/vlak toelaten als
   *niet gespecificeerd*?
