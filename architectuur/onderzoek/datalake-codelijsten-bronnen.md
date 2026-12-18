# Onderzoeksnota: datalake, codelijsten en bronnen

**Stand:** eerste versie (17/12/2026), opgemaakt uit de analyse en de repo's van het team. Aan te
vullen door de tech lead (platformteam) en de functioneel analisten (business) vóór workshop 2, waar
de beslispunten op tafel komen.

**Waarom deze nota.** Na het VHP bepalen twee dingen de koppelingen van DBS het sterkst: waar de
gegevens over exploitaties, inrichtingen en installaties vandaan komen, en hoe DBS met het
dataplatform en de codelijsten van het departement samenwerkt. De analyse zegt *wat* DBS nodig
heeft, niet *langs welk kanaal*. Deze nota zet de feiten op een rij, onderscheidt wat al vastligt van
wat open is, en zegt wie beslist.

## Samenvatting

| # | Vraag | Wat vastligt | Wat open is | Wie beslist |
|---|---|---|---|---|
| 1 | Wat schrijft DBS naar het datalake? | DBS levert aan voor de kerncijfers (UC71, V20, vanaf release 2), via de veralgemeende data-ingest-library | welke gegevens (hangt af van de indicatoren, beslisdocument B14), welk detailniveau, persoonsgegevens | business (B14), team (contract), DPO (persoonsgegevens) |
| 2 | Leest DBS uit het datalake? | de analyse vraagt het nergens | of gegevens over exploitaties, installaties, vergunningen of risicoklassen het best via het dataplatform (LDES) binnenkomen | team, met het platformteam |
| 3 | Waar worden de kerncijfers berekend? | de HHM bekijkt ze "in het datalake" (UC71) | in DBS, als Spark-job of via Trino op het platform | team, met het platformteam |
| 4 | Codelijsten | de codelijst-library wordt veralgemeend; codelijsten van het departement komen uit de `codelijst-*`-pijplijn | per soort lijst het kanaal; het beheer van eigen keuzelijsten (UC83) | team; B7 (wie beheert) is een vraag aan de business |
| 5 | Bronnen van exploitatie-, inrichtings- en installatiegegevens | "bestaande databronnen eerst" (beslisdocument, 16/12/2026) | waaraan het stamdossier hangt (A4) en uit welk systeem de gegevens komen | business (A4), FA's en team (bron en kanaal) |

## 1. Schrijven naar het datalake

**Feiten**

- UC71: "Het systeem levert de gegevens van de applicatie aan het datalake (V20)"; de HHM bekijkt de
  kerncijfers in het datalake. Tellingen die het VHP zelf bijhoudt, worden niet nagebouwd.
- Releaseplan: V20 groeit mee vanaf release 2; elke release levert de kerncijfers over de vorige.
- Welke indicatoren: open (beslisdocument B14).
- Het aanleverpatroon van het platform (uit armos-observaties en armos-data-ingest):
  - per bron een zip met `<record>.parquet`, via HTTP naar de data-ingest-API (v2, client uit OpenAPI);
  - OAuth2 client credentials via Keycloak;
  - een outbox-tabel met backoff, ShedLock en een cron in de app; batches van maximaal 1000 records;
  - het schemacontract staat als YAML in een aparte repo; het platform maakt er Iceberg-tabellen
    `<app>.raw.<naam>` mee;
  - **het platform laadt op kolompositie, niet op naam**: een afwijkende volgorde corrumpeert de data
    stil (armos-observaties, `ARMOS-341-parquet-kolommen.md`).
- De data-ingest-library wordt veralgemeend voor heel Omgeving (beslist 17/12/2026).

**Open**

- Welke gegevens: alleen wat de indicatoren vragen, of de hele toestand van controles, vaststellingen,
  documenten en dossiers zodat nieuwe indicatoren geen nieuwe aanlevering vragen?
- Persoonsgegevens (INSZ, namen van belanghebbenden): horen ze in het datalake? De logging van
  raadplegingen (V10) en de DPIA (V16) gelden dan ook daar.
- Wie is eigenaar van het contract en de dataset (`datasetKey`)?

**Voorlopig voorstel voor workshop 2:** aanleveren per toestandsovergang van de keten (een feitentabel
per soort gebeurtenis: controle gestart, vaststelling geregistreerd, document ondertekend, …) zonder
persoonsgegevens, zodat de kerncijfers op het platform berekend kunnen worden en een nieuwe indicator
geen nieuwe aanlevering vraagt. Een contracttest bewaakt de kolomvolgorde (workshop 5).

## 2. Lezen uit het datalake

**Feiten**

- De analyse noemt het datalake alleen als bestemming. Nergens staat dat DBS er iets uit leest.
- Apps lezen het datalake niet rechtstreeks. Terugstromen gebeurt via een LDES-stream van het
  dataplatform, die de app met LDIO in een eigen schema van haar Postgres schrijft
  (armos-registraties, schema `openldes`). Tussen apps lopen ook read-only DB-views
  (armos-observaties leest de views van armos-registraties).
- Gegevens die DBS van elders nodig heeft (analyse):

  | Gegeven | Bron volgens de analyse | Voorziening |
  |---|---|---|
  | handhavingsdossiers, feiten, stukken, beslissingen | VHP | V06, V07 (inlezing, minstens dagelijks) |
  | codelijsten en rechtsbrononderdelen van het VHP | VHP | V09 |
  | ondernemingen, adressen, percelen | KBO, Adressenregister, percelen (capakey) | V15 |
  | emissiepunten, analyseopdrachten en -resultaten | RIEPR of TOBE (beslisdocument, r. 762) | V19 |
  | risicoklassen (GPBV, Seveso) | "het departement" (A11) | V28 |
  | exploitaties, inrichtingen, installaties, vergunningen | niet bepaald (zie 5) | — |

**Open:** of een van die bronnen via het dataplatform loopt. Voor de risicoklassen en de exploitaties
is het datalake een kandidaat, als ze er al staan.

## 3. Waar de kerncijfers berekend worden

| Optie | Voor | Tegen |
|---|---|---|
| **a. In DBS** (queries, een scherm) | geen afhankelijkheid van het platform; actueel | UC71 legt het raadplegen in het datalake; rapportering belast de operationele databank; dubbel werk naast de departementale rapportering |
| **b. Spark-job op het platform** (zoals armos-spark-aggregate) | past in het platform; schaalt; historiek | nog een component om te bouwen en te beheren; vertraging (batch) |
| **c. Trino-views of de BI-tool van het departement op de raw-tabellen** | geen eigen job; analisten kunnen zelf | afhankelijk van wat het platform aanbiedt voor dashboards (*te bevestigen*) |

**Voorlopig voorstel:** (c), met (b) wanneer een indicator een verwerking vraagt die een view niet
aankan. Hangt af van wat het platformteam aanbiedt om cijfers aan een HHM te tonen.

## 4. Codelijsten

**Feiten**

- `armos-codelijst` is een kleine Java-library (Jena) die één Turtle-bestand van het classpath laadt en
  getypeerde lookups biedt. Ze is volledig ARMOS-specifiek en wordt veralgemeend (beslist 17/12/2026).
- De data komt uit de departementale `codelijst-*`-pijplijn: bron-CSV → SKOS, met SHACL-validatie,
  DCAT-metadata, een datacontract en een changelog; uitgebracht als Maven-artefact
  (`be.vlaanderen.omgeving.data.id.graph:codelijst-…`) in ttl, nt, jsonld, csv en parquet. lvbr en
  armos-registraties gebruiken het.
- ARMOS bewaart codes als concept-URI in tekstvelden, zonder codelijsttabellen, en levert zijn
  codelijst zelf aan het datalake (één keer per versie).
- In deze repo staan al als SKOS: de VHP-codelijsten (`vhp.ttl`, 21 schemes, gegenereerd uit de
  OpenAPI van het VHP, dat zelf geen RDF publiceert), de thesaurus, de gewestelijke
  handhavingsprioriteiten, CSOR (eenheden, rapportering), RIEPR en de vergelijkingsoperatoren.
  VLAREM-rubrieken bestaan alleen als ontwerp.
- UC83: functioneel beheer houdt **eigen** keuzelijsten bij (bv. soorten aanleiding), met versies,
  testen en activeren met een ingangsdatum. Lijsten van het VHP en van registers vallen erbuiten. Wie
  beheert: open (B7).

**Drie soorten lijsten**

| Soort | Voorbeelden | Mogelijk kanaal | Open |
|---|---|---|---|
| **VHP** | rollen, hoedanigheden, soorten bestuursdocument, rechtsbrononderdelen | `vhp.ttl` als `codelijst-vhp`-artefact in de pijplijn, ingelezen met de veralgemeende library; of rechtstreeks uit de VHP-API (V09) | de rechtsbrononderdelen veranderen buiten onze releases om: volstaat een artefact per VHP-release, of moet DBS ze periodiek ophalen? |
| **Registers en departement** | CSOR, thesaurus, handhavingsprioriteiten, risicoklassen, VLAREM-rubrieken | `codelijst-*`-artefacten | bestaan ze al als artefact; wie publiceert de risicoklassen (A11)? |
| **Eigen keuzelijsten** | soorten aanleiding, inspectietypes, … | beheerd in DBS (UC83), in de databank | een artefact past niet: functioneel beheer wijzigt ze tijdens de werking. Moeten ze ook als SKOS naar buiten (datalake, linked data)? |

**Voorlopig voorstel:** de lijsten van het VHP en van registers als artefact via de veralgemeende
library (zoals ARMOS), codes in de databank als concept-URI; de eigen keuzelijsten in DBS, met export
als SKOS naar het datalake.

## 5. Bronnen van exploitatie-, inrichtings- en installatiegegevens

**Feiten**

- Beslisdocument A4 (*Stamdossier: waaraan hangt het?*), uitgesteld op 08/12/2026, met twee
  voorstellen:
  - per **voorwerp van toezicht**: de exploitatie waar er een is, anders de persoon of het perceel;
  - per **ingedeelde inrichting of activiteit** (met inrichtingsnummer), of per erkenning.
  Beslist is wel: het stamdossier is een eigen soort dossier dat nooit sluit, en een klacht zonder
  gekende bron bestaat zonder stamdossier.
- "Bestaande databronnen eerst" (beslisdocument, 16/12/2026): wat het departement, het VHP, de KBO,
  de basisregisters of CSOR al beheert, wordt opgehaald.
- RIEPR is een hergebruikt domeinmodel in deze repo (exploitant, exploitatie, installatie,
  emissiepunt); emissiepunten komen uit RIEPR of TOBE.
- Uit welk systeem en langs welk kanaal de exploitaties, inrichtingen, installaties en vergunningen
  komen, staat nergens.

**Waarom het telt.** Bijna elke use case vertrekt van een stamdossier: aanleiding (UC01), planning
(UC02), voorbereiding (UC03), controle (UC05), risicoklasse (UC84). Het is waarschijnlijk de
belangrijkste koppeling na het VHP, en het anker van het domeinmodel.

**Te doen vóór workshop 2**

- FA's: A4 voorleggen aan de business.
- FA's en team: per gegeven (exploitatie, inrichting, installatie, vergunning, emissiepunt) het
  bronsysteem, het kanaal (API, LDES via het dataplatform, artefact, kopie) en de actualiteit die DBS
  nodig heeft. Een tabel zoals die onder 2.

**Als het niet op tijd lukt:** workshop 2 ontwerpt de koppeling zo dat de bron later vervangen kan
worden (een eigen poort in DBS, met een voorlopige implementatie).

## 6. Wie beslist wat

| Punt | Wie |
|---|---|
| welke indicatoren (B14) | business |
| wie beheert keuzelijsten, formulieren en sjablonen (B7) | business |
| waaraan het stamdossier hangt (A4) | business, via de FA's |
| persoonsgegevens in het datalake | functionaris voor gegevensbescherming (V16) |
| bronsystemen van exploitatiegegevens | FA's, met de eigenaars van die systemen |
| wat het platform aanbiedt (LDES-streams, dashboards, BI) | platformteam |
| kanaal, contract, waar de cijfers berekend worden, codelijsten in de code | het team, in workshop 2 |
