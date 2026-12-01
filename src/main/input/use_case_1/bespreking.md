# Bespreking: use case 1, geplande milieu-inspectie bij een galvanisatiebedrijf

## 1. Wat stelt dit voorbeeld voor?

Een toezichthouder van een Vlaamse inspectiedienst voert op 10 maart 2026 een geplande controle uit
bij een (fictief) galvanisatiebedrijf dat gezuiverd bedrijfsafvalwater loost via één lozingspunt. Hij
leest het debiet af, meet pH en temperatuur, neemt een staal met tegenstaal, stelt vast dat een bypass
rond de ionenwisselaar openstaat en dat drie maanden zelfcontrole ontbreken. Het labo meet 1,84 mg/L
nikkel tegenover een grenswaarde van 0,5 mg/L. Daarop volgen een waarschuwing, een
beveiligingsbeslissing, een proces-verbaal, een opvolgende controle en een sanctiebeslissing.

Bron: [`source/use_case_1.md`](source/use_case_1.md), geconstrueerd naar het Kaderdecreet Vlaamse
Handhaving (KVH, ELI <https://www.ejustice.just.fgov.be/eli/decreet/2023/07/14/2023044829/justel>) en
titel XVI van het DABM. Alle gegevens over bedrijf, personen, nummers en meetwaarden zijn fictief.

Het voorbeeld beantwoordt de twaalf domeinvragen van de use case (§8 daar):

| # | Vraag (kort) | Waar in de data |
|---|---|---|
| 1 | welke controle, wanneer, door wie, bij wie, aanleiding | `exec:controle-2026-03-10`: `prov:startedAtTime`/`endedAtTime`, `prov:qualifiedAssociation` (toezichthouder, plan), `prov:atLocation` → exploitatielocatie → `prov:wasAttributedTo` exploitant, `prov:wasInfluencedBy` handhavingsprogramma |
| 2 | welk emissiepunt, welke installatie loost erop | `ent:lozing-LP1` (feature of interest), `inst:lozingspunt-LP1`, `inst:waterzuivering-AWZI1 sosa:hasSubSystem` LP1 |
| 3 | welke stof, concentratie, vracht | analyses nikkel en zink, `exec:dagvracht-nikkel-LP1` (64 g/dag) |
| 4 | welke grenswaarde, uit welke vergunning en voorwaarde | `ent:grenswaarde-nikkel-LP1 dct:source` voorwaarde; vergunning `ov:inhoud` voorwaarde |
| 5 | wie nam het staal, wanneer, welk labo, methode, resultaten | `exec:staalname-…` (toezichthouder, 10:20), analyses met `sosa:madeBySensor` ICP-OES en `prov:wasAssociatedWith` labo; tegenstaal apart |
| 6 | metingen ter plaatse, met welk toestel | `exec:ph-LP1`, `exec:temperatuur-LP1` (PH-12), `exec:debiet-LP1` (DM-LP1) |
| 7 | wat gerapporteerd, wat ontbreekt | `exec:imjv-2024-vracht-nikkel` (3,9 kg/jaar), `exec:inzage-meetregister` (3 maanden) |
| 8 | welke vaststellingen, welke kwalificatie | normtoetsen (`true`/`false`), `exec:gedraging-lozing-bypass ov:juridischeKwalificatie begrip:misdrijf` |
| 9 | welke bewijsstukken per vaststelling | `ent:proces-verbaal-… dossier:beschrijft` en `dct:references`; foto's, verklaring, bewijs van staalname, analyserapporten |
| 10 | welke instrumenten, door wie, wanneer, rechtsgrond, termijn | stukken met `dossier:auteur`, `dct:issued`, `eli:based_on`, `ov:termijn` |
| 11 | is de maatregel uitgevoerd, hoe vastgesteld | `ent:melding-uitvoering`, `exec:opvolgende-controle-…` (0,21 mg/L), `ent:attest-uitvoering` |
| 12 | welke beslissing en sanctie | `ent:sanctiebeslissing` (`dct:type begrip:sanctiebeslissing`), `ent:geldboete` (12 000 euro) |

## 2. Kleurlegenda

| Kleur | SOSA/PROV-concept | Betekenis in het domein |
|---|---|---|
| Paars (#7f59ae) | `p-plan:Plan` / `p-plan:Step` | inspectietype en zijn stappen |
| Oranjerood (#fe7130) | `p-plan:Variable` | meetwaarde, grenswaarde |
| Blauw (#60c4e4) | Platform / System / Sensor, agenten | exploitatie, installaties, toestellen, toezichthouder |
| Roze (#e54b89) | Observation / Sampling / Activity / Deployment | controle, metingen, staalname, analyses, toetsen, gedraging, inzet |
| Oranje (#f8b622) | resultaat, staal, lozing, stuk, voorschrift | waarden en entiteiten |
| Lichtgeel (subgraaf) | afgeleide observaties | dagvracht, normtoets |

## 3. Infrastructuur (blauwe nodes)

- **Exploitatie volgens RIEPR.** `inst:exploitatielocatie-fictief` is een `riepr:Exploitatielocatie`
  (een `sosa:Platform`) die de galvanisatielijn GL1, de waterzuivering AWZI1 en lozingspunt LP1 host.
  GL1 en AWZI1 zijn `riepr:Installatie` met `dct:type` uit de RIEPR-codelijst
  (`productie_installatie`, `waterzuivering`), LP1 een `riepr:Emissiepunt` van type `lozingspunt`.
  De verplichte registergegevens van RIEPR (`dct:created`, `dct:modified`, `dct:issued`,
  `riepr:inGebruikVanaf`, `adms:status`) zijn fictief.
- **`sosa:hasSubSystem`**: AWZI1 → ionenwisselaar, bypassleiding, LP1; LP1 → debietmeter DM-LP1. Zo
  beantwoordt de data "welke installatie loost op LP1".
- **Bypassleiding**: `sosa:System` én `sosa:FeatureOfInterest`, omdat de toezichthouder haar stand
  vaststelt (T3).
- **Controleputje**: `sosa:Platform`, de plaats van meting en staalname. De lozing staat er met
  `prov:atLocation` (geen coördinaten in de bron, R11).
- **Toestellen**: debietmeter DM-LP1 (van de exploitant, `prov:wasAttributedTo`), pH-meter PH-12 en
  camera CAM-07 (van de inspectiedienst), ICP-OES van Labo Fictief; elk `sosa:Sensor` met
  `sosa:implements` naar de stap die het uitvoert.
- **Toezichthouder**: `prov:Person` én `sosa:Sensor` (R1: een persoon die waarnemingen doet). Hij
  stelt vast, leest af, schat en toetst. `prov:actedOnBehalfOf` de inspectiedienst; `dct:type
  begrip:toezichthouder`.
- **Andere agenten**: exploitant (`riepr:Exploitant`, met `prov:hadPrimarySource` de VKBO-organisatie
  die RIEPR vraagt), vertegenwoordiger (`prov:actedOnBehalfOf` de exploitant), labo's, herstelinstantie,
  beboetingsinstantie, openbaar ministerie.

## 4. Observatie/Actuatie-structuur (roze nodes)

| IRI | observedProperty | usedProcedure | resultaat | hasFeatureOfInterest |
|---|---|---|---|---|
| `exec:rondgang-bypass` | `prop:stand-bypass` | `step:rondgang` | `"open"@nl` | `inst:bypass-AWZI1` |
| `exec:debiet-LP1` | PAS_1838 debiet | `step:debiet-aflezen` | 34,8 m³/dag | `ent:lozing-LP1` |
| `exec:ph-LP1` | PAS_2117 pH | `step:meting-ter-plaatse` | 8,2 | `ent:lozing-LP1` |
| `exec:temperatuur-LP1` | PAS_2113 temperatuur | `step:meting-ter-plaatse` | 21,4 °C | `ent:lozing-LP1` |
| `exec:staalname-S-2026-0311-01` (Sampling) | — | `step:staalname` | staal en tegenstaal | `ent:lozing-LP1` |
| `exec:analyse-nikkel-S-2026-0311-01` | PAS_800 Ni t | `step:labo-analyse` | 1,84 mg/L | staal (ultiem: lozing) |
| `exec:analyse-zink-S-2026-0311-01` | PAS_861 Zn t | `step:labo-analyse` | 1,12 mg/L | staal (ultiem: lozing) |
| `exec:analyse-nikkel-S-2026-0311-01T` | PAS_800 Ni t | `step:labo-analyse` | 1,79 mg/L | tegenstaal (ultiem: lozing) |
| `exec:inzage-meetregister` | `prop:ontbrekende-zelfcontroles` | `step:inzage-meetregister` | 3 | `ent:meetregister-LP1` |
| `exec:imjv-2024-vracht-nikkel` | PAS_802 Ni t vracht | — | 3,9 kg/jaar | `ent:lozing-LP1` |
| `exec:dagvracht-nikkel-LP1` (afgeleid) | PAS_802 Ni t vracht | `step:vrachtschatting` | 64 g/dag | `ent:lozing-LP1` |
| `exec:normtoets-nikkel-LP1` (afgeleid) | `prop:overschrijding-grenswaarde` | `step:normtoets` | `true` | `ent:lozing-LP1` |
| `exec:overschrijdingsfactor-nikkel-LP1` (afgeleid) | `prop:overschrijdingsfactor` | `step:normtoets` | 3,68 | `ent:lozing-LP1` |
| `exec:normtoets-zink/ph/temperatuur/debiet-LP1` (afgeleid) | `prop:overschrijding-grenswaarde` | `step:normtoets` | `false` | `ent:lozing-LP1` |
| `exec:analyse-nikkel-S-2026-0506-01` (opvolging) | PAS_800 Ni t | `step:labo-analyse` | 0,21 mg/L | staal 0506 (ultiem: lozing) |

Er is geen `sosa:ObservationCollection`: de observaties hebben verschillende features of interest,
procedures en sensoren, en de controle (`exec:controle-2026-03-10`, een `prov:Activity`) groepeert ze
al via `dct:isPartOf` en de stappen van het plan.

Andere activiteiten: de controle zelf (`dct:type begrip:toezicht`), betreding, raadgeving,
waarschuwing, voorbereiding, de opvolgende controle en de regularisatie door de exploitant
(`dct:type begrip:administratieve_regularisatie`). De twee **gedragingen** (`exec:gedraging-…`) zijn
activiteiten van de exploitant, deel van de exploitatie.

## 5. Procedure en Property

**Plan en stappen.** `plan:geplande-controle-lozing` is het inspectietype; elke `p-plan:Step` is via
`pplan-sosa.ttl` een `sosa:Procedure`. Stappen met waarnemingen zijn ook `sosa:ObservingProcedure`,
de staalname een `sosa:SamplingProcedure` (vereist door `sosa:Sampling`). Volgorde met
`p-plan:isPrecededBy`; input- en outputvariabelen met `p-plan:hasInputVar`/`hasOutputVar`; de
concrete waarden met `p-plan:correspondsToVariable`.

| Stap | Uitgevoerd door (`sosa:implements`) | Gebruikt door |
|---|---|---|
| `step:rondgang` | toezichthouder, camera | `exec:rondgang-bypass` |
| `step:debiet-aflezen` | debietmeter, toezichthouder | `exec:debiet-LP1` |
| `step:meting-ter-plaatse` | PH-12 | `exec:ph-LP1`, `exec:temperatuur-LP1` |
| `step:staalname` | — (de toezichthouder via `prov:wasAssociatedWith`) | beide staalnames |
| `step:labo-analyse` | ICP-OES | de analyses |
| `step:inzage-meetregister` | toezichthouder | `exec:inzage-meetregister` |
| `step:vrachtschatting` | toezichthouder | `exec:dagvracht-nikkel-LP1` |
| `step:normtoets` | toezichthouder | normtoetsen, overschrijdingsfactor |

**Properties.** De parameters zijn CSOR-parameteraspecten: PAS_800 (Ni t, massaconcentratie),
PAS_802 (Ni t, vracht per tijd), PAS_861 (Zn t, massaconcentratie), PAS_2117 (pH), PAS_2113
(temperatuur), PAS_1838 (debiet). Ze komen uit het register
[codelijst-csor-parameteraspect](https://github.com/milieuinfo/codelijst-csor-parameteraspect); de
validatie kent ze via een
[uittreksel](../../resources/be/vlaanderen/omgeving/data/id/conceptscheme/csor/parameteraspect/parameteraspect-uittreksel.nt)
dat [`scripts/csor_parameteraspect_uittreksel.py`](../../../../scripts/csor_parameteraspect_uittreksel.py)
uit de voorbeelden afleidt. De CSOR-ontologie maakt een parameteraspect geen `sosa:Property`; de data
typeert ze daarom zelf zo. Eigen properties (`prop:`) voor wat geen parameter is: de stand
van de bypass, het aantal maanden zonder zelfcontrole, de overschrijding van een grenswaarde en de
overschrijdingsfactor.

## 6. Modelleer-keuzes toegelicht

**Waarom drie lagen?**
Verworpen alternatief: een plat model met één `sosa:ObservationCollection`. Gekozen: plan, inzet en
uitvoering (R4). Motivering: de controle volgt een inspectietype met stappen, en elke handeling moet
herleidbaar zijn naar de stap van het plan.

**Waarom de lozing als feature of interest?**
Verworpen alternatief: het lozingspunt of het controleputje als feature of interest. Gekozen: patroon
*Emission as feature of interest* ([`patterns.md`](../../../../oslo-ld-kit/guide/patterns.md#emission-as-feature-of-interest)): `ent:lozing-LP1` is een `prov:Entity`, gegenereerd
door de exploitatie; het staal is er een `sosa:Sample` van, met `sosa:hasUltimateFeatureOfInterest`
op de analyses (R8). Motivering: de vragen gaan over wat het bedrijf loost (concentratie, vracht,
naleving), niet over de toestand van een plaats. De lozing is ook een `riepr:Emissie`, met
`prov:wasDerivedFrom` het proces (verplicht in RIEPR).

**Waarom de vaststelling als toets (afgeleide observatie)?**
Verworpen alternatief: een eigen klasse `Vaststelling` met een relatie naar meetwaarde en voorschrift.
Gekozen: zoals de drempeltoets in OSLOthema-SSNSOSA-VL
([`drempelwaarden/toetsing.ttl`](https://github.com/Informatievlaanderen/OSLOthema-SSNSOSA-VL/blob/main/src/main/input/drempelwaarden/toetsing.ttl)): een
`sosa:Observation` met de meetwaarde én de grenswaarde als `sosa:hasInputValue` en een booleaans
resultaat (R7, R13). Motivering: de vergelijking is een waarneming over de lozing; de grenswaarde
blijft herleidbaar. De vaststelling ter plaatse (open bypass) en de inzage van het meetregister zijn
gewone observaties. Wat een *vaststelling* in de taal van de business is (de toets, de gedraging, of
het stuk dat ze vastlegt), is een open punt voor het beslisdocument.
<!-- TODO: is een vaststelling de toets van een meetwaarde aan een norm, de vastgestelde gedraging, of een onderdeel van het proces-verbaal? -->

**Waarom de kwalificatie op de gedraging, met `ov:juridischeKwalificatie`?**
Verworpen alternatief: `dct:type begrip:misdrijf` op de toets of op de lozing. Gekozen: de
**gedraging** (thesaurus: "handelen of nalaten te handelen") is een `prov:Activity` van de exploitant,
en krijgt `ov:juridischeKwalificatie begrip:misdrijf` (AP Omgevingsvergunning, bereik
`ov:JuridischeCategorie`, "juridisch verankerde typeringen"). Motivering: een misdrijf is een
gedraging, geen meting; de kwalificatie is juridisch, geen soort (R18). Gevolg: `begrip:misdrijf` wordt
door inferentie een `ov:JuridischeCategorie`. Vaststelling 2 heeft nog geen kwalificatie (inbreuk of
misdrijf hangt af van de inbreukenlijst, use case §10.2).
<!-- TODO: staat het niet uitvoeren van zelfcontroles op de inbreukenlijst (DABM art. 16.6.6, §1)? Dan krijgt exec:gedraging-zelfcontrole ov:juridischeKwalificatie begrip:inbreuk, anders begrip:misdrijf. -->

**Waarom grenswaarden als `qudt:QuantityValue` met boven- en ondergrens?**
Verworpen alternatieven: `csor:Drempelwaarde` (gedefinieerd als *rapporteringsdrempel*, met
verplichte rapporteringsgroep en drempelwaardetype: past niet op een lozingsnorm), en een waarde met
een `vergelijkingsoperator`. Gekozen: `qudt:upperBound` (en `qudt:lowerBound` voor pH), met
`csor:voorParameterAspect` voor de parameter en `dct:source` naar de bijzondere voorwaarde. Motivering:
een interval drukt ≤ en "tussen" uit zonder extra codelijst. Grenzen inbegrepen (staat in de
procedure van `step:normtoets`). De relatie voorwaarde → grenswaarde is met `dct:source` zwak
uitgedrukt: kandidaat voor een eigen term (zie *Nieuwe termen*).

**Waarom de vergunningsvoorwaarden als `ov:Verbintenis`?**
Gekozen: de vergunning is een `ov:Vergunning` (volgens het AP een rechtshandeling en zaakhandeling)
met `ov:inhoud` de bijzondere voorwaarden; de vergunde toestand (`ov:VergundeToestand`,
`ov:normatieveBepaling`) is de input van de voorbereiding. Een voorwaarde is een `ov:Verbintenis`
(rechtsplicht), met `dct:type begrip:milieuvoorschrift` en `ov:voorwerp` de exploitatie. De vijf
lozingsnormen zijn één voorwaarde; de use case splitst ze niet.

**Waarom de exploitatie niet als `riepr:Exploitatie`?**
De [kopie van RIEPR](../../resources/be/vlaanderen/omgeving/data/ns/riepr/riepr.ttl) in dit project
(gelijk aan [de bron in RIE-IEPR](https://github.com/milieuinfo/RIE-IEPR/blob/main/src/main/resources/be/vlaanderen/omgeving/riepr/data/ns/riepr/riepr.ttl)) legt de restricties van
`riepr:Exploitatie` op `ssn:deployedOnPlatform` en `ssn:implements`, termen die SSN/SOSA 2023 niet meer
kent (R14; `sosa:deployedOnPlatform`, `sosa:implements`). Getypeerd als `riepr:Exploitatie` geeft de
data dus SHACL-fouten die ze niet kan oplossen zonder onbestaande termen te gebruiken. De exploitatie
is hier `sosa:Deployment` en `ov:Activiteit`. OSLOthema-SSNSOSA-VL heeft een
[herwerkte kopie](https://github.com/Informatievlaanderen/OSLOthema-SSNSOSA-VL/blob/main/src/main/resources/be/vlaanderen/omgeving/data/ns/riepr/riepr.ttl) met `sosa:`. Hetzelfde geldt voor `adms:status`: de RIEPR-restrictie vraagt een `adms:Status`, en dat zijn
alleen de individuen in de RIEPR-ontologie (`riepr:inGebruik`), niet de concepten van de codelijst
`status-type`.
<!-- TODO: RIE-IEPR: de ssn:-termen in riepr.ttl vervangen door sosa: (zoals in OSLOthema-SSNSOSA-VL) en daarna opnieuw kopiëren; dan krijgt dep:exploitatie-fictief ook riepr:Exploitatie. -->

**Waarom stukken als `dossier:Stuk`, met `eli:based_on` voor de rechtsgrond?**
Gekozen: elk document (foto's, verklaring, bewijs van staalname, raadgeving, waarschuwing, beslissingen,
proces-verbaal, verslag, attest) is een `dossier:Stuk` in het inspectiedossier (`dossier:Dossier`,
neerslag van de zaak `dbo:Case`), met `dossier:auteur`, `dct:issued` en `dossier:beschrijft`. Het soort
beslissing komt uit de thesaurus waar die een begrip heeft (`bestuurlijke_beveiligingsbeslissing`,
`sanctiebeslissing`). De rechtsgrond is `eli:based_on` naar een artikel als
`eli:LegalResourceSubdivision` van het KVH. Gevolg: `eli:based_on` heeft domein `eli:Work`, dus elk
stuk met een rechtsgrond is ook een `eli:Work`. Dat past voor een beslissing (een werk dat zijn
bevoegdheid uit een artikel haalt), minder voor een bewijs van staalname. Activiteiten krijgen geen
rechtsgrond: daarvoor bestaat geen term.
Termijnen met `ov:termijn` (bereik `time:TemporalDuration`), hoewel de definitie spreekt over de
termijn van een procedure.
Geen `dossier:Procedurestap`: de uitlijning van OSLO Dossier met P-PLAN/PROV ligt nog open.

**Waarom de toezichthouder als sensor?**
Verworpen alternatief: een "rekenblad" of toepassing als sensor voor vrachtschatting en toetsen
(zoals in [`drempelwaarden/toetsing.ttl`](https://github.com/Informatievlaanderen/OSLOthema-SSNSOSA-VL/blob/main/src/main/input/drempelwaarden/toetsing.ttl)). Gekozen: de toezichthouder, want de bron noemt geen
toepassing. R1 laat een persoon toe als sensor. Gevolg: hij is `prov:Person` (agent) en `sosa:Sensor`
(entiteit); PROV-O verklaart die niet disjunct.

**Waarom bestaande vocabularia?** (R17) Alle termen komen uit de geladen kern (SOSA, PROV-O, P-PLAN,
QUDT, OWL-Time, DCTERMS) of uit de modellen die het projectprofiel noemt (RIEPR, AP
Omgevingsvergunning, OSLO Dossier, ELI, CSOR, thesaurus). `dbo:Case` is de zaak van OSLO Dossier. Er
is geen nieuw vocabularium geladen.

**Eenheden (R3).** CSOR, met de QUDT-mapping uit het register: E_1 mg/L → `unit:MilliGM-PER-L`, E_10
g/dag → `unit:GM-PER-DAY`, E_12 kg/jaar → `unit:KiloGM-PER-YR`, E_45 m³/dag → `unit:M3-PER-DAY`, E_62
°C → `unit:DEG_C`, E_74 "Geen" → `unit:UNITLESS` (voor pH en de overschrijdingsfactor). CSOR heeft
geen euro: de geldboete gebruikt `unit:CCY_EUR` (QUDT), de enige uitzondering. De data typeert de
gebruikte CSOR-eenheden als `qudt:Unit`; de versoepeling van `qudt:hasQuantityKind` en
`qudt:hasDimensionVector` staat in [`ontologies/qudt-unit-register.ttl`](../../resources/ontologies/qudt-unit-register.ttl)
(overgenomen uit [`waterkwaliteit.ttl`](https://github.com/Informatievlaanderen/OSLOthema-SSNSOSA-VL/blob/main/src/main/resources/be/vlaanderen/data/ns/waterkwaliteit/waterkwaliteit.ttl)
van OSLOthema-SSNSOSA-VL) en gaat op in `inspectie.ttl` in fase 2.

**Bewust behouden SHACL-warnings (R2).**
- `exec:analyse-nikkel-S-2026-0311-01T` en `exec:analyse-nikkel-S-2026-0506-01`: geen
  `sosa:madeBySensor`; de bron noemt toestel en (voor 0506) labo niet.
- `exec:imjv-2024-vracht-nikkel`: geen `sosa:madeBySensor` en `sosa:usedProcedure`; de bepalingsmethode
  van de gerapporteerde jaarvracht is niet gegeven.

**Inverse relaties en restricties van SOSA.** SSN/SOSA 2023 vraagt op elke `sosa:FeatureOfInterest`
minstens één `sosa:isFeatureOfInterestOf`; de data geeft die inverse daarom volledig (§9).

**Niet gemodelleerd.** De identiteit van de vertegenwoordiger (T2: persoonsgegevens), de registers
(maatregelenregister, sanctieregister) als bron van de historiek (V4: leeg), de bestemmelingen van
de stukken (alleen in het label), het einde van de controle (T10, `prov:endedAtTime`), de
dwangsom (alleen in het label), de seponering door stilzwijgen (O7, alleen in het label van de
beslissing tot vervolging) en de publieke schade (use case §6).
<!-- TODO: welke handhavingsprioriteit uit de gewestelijke codelijst hoort bij een programma voor zware metalen? Geen van de zeven begrippen past duidelijk. -->

### Nieuwe termen (invoer voor fase 2)

Het voorbeeld gebruikt nog geen `insp:`-termen. Waar het zich behelpt, zijn dit de kandidaten:

| Kandidaat | Nu in de data | Waarom geen bestaande term volstaat |
|---|---|---|
| `insp:Controle` ⊂ `prov:Activity` | `prov:Activity` + `dct:type begrip:toezicht` | de controle heeft eigen regels (een plan, een toezichthouder, een zaak); nog geen begrip *controle* in de thesaurus |
| `insp:aanleiding` + codelijst (proactief/reactief, gepland, klacht, …) | `prov:wasInfluencedBy` handhavingsprogramma; type alleen in het label | geen term en geen codelijst voor het type aanleiding |
| `insp:Vaststelling` en zijn relatie met toets, gedraging en stuk | toets als observatie; `dossier:beschrijft` vanuit het PV | zie de TODO hierboven; beslisdocument |
| `insp:grenswaarde` (voorschrift → grenswaarde) | `dct:source` van grenswaarde naar voorwaarde | `dct:source` zegt alleen "afgeleid uit"; ook het emissiepunt waarvoor de norm geldt, is niet uitgedrukt |
| `insp:rechtsgrond` (handeling → artikel) | `eli:based_on` alleen op stukken | `eli:based_on` maakt het onderwerp een `eli:Work`; voor activiteiten (staalname, betreding) is er geen term |
| `insp:bestemmeling` (stuk → agent) | alleen in het label | het PV gaat naar het openbaar ministerie, met afschrift aan twee instanties |
| `insp:termijn` | `ov:termijn` | de definitie van `ov:termijn` gaat over een procedure, niet over een beslissing |
| begrip *gedraging* als klasse | `prov:Activity` + `ov:juridischeKwalificatie` | R18: heeft de gedraging eigen regels (dader, periode, kwalificatie)? Dan een klasse |

## 7. Tijdsmodellering

- **Tijdstippen** (R12): `time:Instant` met `time:inXSDDateTimeStamp`, Europe/Brussels, op 10 maart
  2026 `+01:00` (de bron geeft lokale tijd). Meting ter plaatse 10:15, staalname 10:20. De analyses
  van een staal hebben als `sosa:phenomenonTime` het tijdstip van de staalname: het afvalwater werd
  toen bemonsterd, niet in het labo.
- **Periodes**: `time:Interval`, halfopen. Het debiet over de laatste 24 uur (9 maart 10:05 tot 10
  maart 10:05) is het interval van de debietmeting, de dagvracht en de debiettoets. De ontbrekende
  zelfcontroles: 1 december 2025 tot 1 maart 2026. De gerapporteerde jaarvracht: het jaar 2024.
- **Activiteiten**: `prov:startedAtTime`/`prov:endedAtTime` (`xsd:dateTime` met tijdzone) voor de
  controle (09:05–11:20) en haar deelactiviteiten.
- **`sosa:resultTime`**: bij het aflezen van de debietmeter (10:05) en de inzage van het register
  (10:40), waar het resultaat beschikbaar wordt op een ander tijdstip dan het fenomeen.
- **Data zonder tijd**: datums van stukken met `dct:issued` (`xsd:date`); de opvolgende controle
  alleen met `time:inXSDDate` (geen uur in de bron). De datum van een labo-resultaat staat op het
  analyserapport, niet op de observatie.

## 8. Prefixen en IRI-structuur

| Prefix | Basis-IRI | Tijdelijk of persistent |
|---|---|---|
| `plan:` `step:` `var:` `dep:` `exec:` `ent:` `inst:` `prop:` `agent:` `rechtsgrond:` | `https://example.org/inspectie/<laag>/` | illustratief (R10); productie-IRI's onder `https://data.omgeving.vlaanderen.be/id/inspectie/…`, vast te leggen in het beslisdocument |
| `begrip:` | `https://data.omgeving.vlaanderen.be/id/concept/inspectie_thesaurus/` | voorlopig (thesaurus) |
| `csor-eenheid:`, `csor-parameteraspect:` | `https://data.omgeving.vlaanderen.be/id/concept/csor/…/` | persistent |
| `riepr-installatie:`, `riepr-emissiepunt:`, `riepr-emissie:` | `https://data.omgeving.vlaanderen.be/id/concept/riepr/…/` | persistent |
| `riepr:` | `https://data.riepr.omgeving.vlaanderen.be/ns/riepr#` | persistent |
| `csor:` | `https://data.omgeving.vlaanderen.be/ns/csor#` | persistent |
| `ov:` | `https://data.vlaanderen.be/ns/omgevingsvergunning#` | persistent |
| `dossier:` | `https://data.vlaanderen.be/ns/dossier#` | persistent |
| `eli:` | `http://data.europa.eu/eli/ontology#` | persistent |
| `dbo:` | `http://dbpedia.org/ontology/` | persistent |
| `sosa:`, `prov:`, `p-plan:`, `time:`, `qudt:`, `unit:`, `dct:`, `org:`, `adms:`, `rdfs:`, `xsd:` | W3C, QUDT, DCMI | persistent |

Het KVH is gerefereerd met zijn ELI op het Belgisch Staatsblad. De artikels hebben illustratieve IRI's
(`rechtsgrond:`), `eli:is_part_of` het decreet.
<!-- TODO: heeft het Belgisch Staatsblad ELI's per artikel, of moet het project de artikels zelf identificeren? -->

Blank nodes alleen voor tijdstippen, termijnen, kwalificeerde associaties en resultaten die niemand
van buitenaf refereert. Resultaten die een toets of vrachtschatting als input gebruikt, en gedeelde
tijdstippen, hebben een IRI.

## 9. Inverse relaties

- `sosa:isFeatureOfInterestOf` op de lozing, de bypass, het meetregister en de stalen, naar alle
  observaties, staalnames en de inzet die ze als feature of interest hebben: SSN/SOSA 2023 vereist
  er minstens één (gegenereerde shape), en de volledige lijst houdt de inverse consistent.
- `sosa:hosts` (exploitatielocatie → installaties) en `sosa:isHostedBy` (installaties →
  exploitatielocatie) beide, zoals in het [RIEPR-voorbeeld](https://github.com/Informatievlaanderen/OSLOthema-SSNSOSA-VL/blob/main/src/main/input/riepr/riepr_herzien.ttl) van OSLOthema-SSNSOSA-VL.
- Niet opgenomen: `sosa:isSampleOf` ↔ `sosa:hasSample`, `sosa:madeObservation`,
  `prov:generated` ↔ `prov:wasGeneratedBy` voor de stukken. Ze volgen uit de inferentie en dienen geen
  vraag van de use case.
