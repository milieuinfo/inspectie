# CLAUDE.md — inspectie

## §1 — Projectidentiteit

Analyse van een nieuwe applicatie voor **inspectie binnen het beleidsdomein Omgeving** (Vlaanderen):
toezicht, vaststellingen en handhaving bij exploitaties, installaties en vergunningen.

**Eerst de thesaurus.** De analyse vertrekt van een thesaurus van de termen uit de business-analyse
(SKOS, `src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/inspectie_thesaurus/`):
businesstaal met definitie en bron, zonder modelkeuzes. Termen en definities komen uit het
materiaal van de business-analyse, nooit verzonnen. Modelleren gebeurt in twee stappen: eerst met
de geladen, abstracte ontologieën (SSN/SOSA, PROV-O, P-PLAN, RIEPR, …), daarna ingevuld met de
businesstaal: elk begrip krijgt een plaats als subklasse of als codelijstbegrip (R18).

Daarna verloopt het project in drie fasen, in deze volgorde:

1. **Datavoorbeelden** — concrete inspectiecasussen als Linked Data, gemodelleerd met de kit
   [`oslo-ld-kit`](https://github.com/milieuinfo/oslo-ld-kit) en gevalideerd met
   [`ld-mcp`](https://github.com/milieuinfo/ld-mcp), zoals in OSLOthema-SSNSOSA-VL.
2. **Ontologie** — pas daarna wordt uit de voorbeelden een domeinontologie `inspectie.ttl`
   afgeleid (skill `design-ontology`). Ze is tegelijk de bron van het applicatieprofiel (SHACL).
3. **Generatie** — uit de ontologie worden met [ODDToolkit](https://github.com/milieuinfo/oddtoolkit)
   het databankschema (SQL), Java- en TypeScript-klassen, SHACL en diagrammen gegenereerd, zoals in
   RIE-IEPR.

Begin geen ontologie of generatie zolang de datavoorbeelden de domeinvragen niet beantwoorden.

**Modelleerregels, patronen en werkwijzen** staan in de kit (Engelstalig), als git-subtree in
`oslo-ld-kit/`: de gids (`guide/`, regels R1–R18, onderaan geïmporteerd) en de skills, gekopieerd
naar `.claude/skills/` (`new-example`, `map-source-data`, `revise-mapping`, `alternative-mapping`,
`decision-document`, `design-ontology`, `align-ontologies`). Dit bestand bevat enkel wat eigen is
aan dit project. Wijzig nooit `oslo-ld-kit/` of `.claude/skills/` hier, maar de repo van de kit.

---

## §2 — Projectprofiel

| Instelling | Waarde |
|---|---|
| Voorbeelden | `src/main/input/<casus>/` |
| Ontologieën | `src/main/resources/` (geladen door `ld-vocab`) |
| Documenttaal | Nederlands (README, bespreking, opdracht, beslisdocumenten) |
| Bestandsnamen | bespreking `bespreking.md`, oefening `opdracht.md`, herziening `<naam>_herzien.ttl`, vergelijking `<naam>_vergelijking.mmd`, alternatief `alternatief/`, beslisdocument `beslisdocument.md` |
| Sectietitels bespreking | de Nederlandse titels uit `guide/discussion-document.md` (`## 1. Wat stelt dit voorbeeld voor?` …) |
| Tijdzone (R12) | `Europe/Brussels`: `+01:00` in de winter, `+02:00` tijdens de zomertijd |
| Eenhedenregister (R3) | CSOR, prefix `csor-eenheid:` (`<https://data.omgeving.vlaanderen.be/id/concept/csor/eenheid/>`) |
| Eigen namespace (voorlopig) | `insp:` = `<https://data.omgeving.vlaanderen.be/ns/inspectie#>`; instanties onder `<https://data.omgeving.vlaanderen.be/id/inspectie/…>`. Definitief vast te leggen in het beslisdocument |
| Thesaurus (voorlopig) | `conceptscheme:inspectie_thesaurus` (`<https://data.omgeving.vlaanderen.be/id/conceptscheme/inspectie_thesaurus>`), begrippen onder `<https://data.omgeving.vlaanderen.be/id/concept/inspectie_thesaurus/<slug>>`, zoals de codelijsten van het departement; per begrip verplicht `skos:prefLabel`@nl, `skos:definition`@nl, `skos:inScheme` en een bron: `dc:source` (DC Elements) als tekst (bv. het artikel), `dct:source` alleen met een IRI (bv. de ELI van een decreet); sjabloon in het bestand |
| Hergebruikte domeinmodellen | `riepr:` (exploitant, exploitatie, installatie, emissiepunt), `ov:` (AP Omgevingsvergunning), `dossier:` (OSLO Dossier: zaak, dossier, stuk, procedurestap), CPSV-AP, `eli:` (ELI: regelgeving), `vlaremrubrieken`, CSOR, gewestelijke handhavingsprioriteiten, codelijsten van het VHP (`conceptscheme:vhp_*`) |
| Vlaams Handhavingsplatform (VHP) | De applicatie geeft vaststellingen en maatregelen/herstel door aan het VHP (`analyse/vhp-afstemming.md`). De werkprocessen van de applicatie zijn die van onze inspectie, niet die van het VHP: de API-specificatie is bindend voor wat we doorgeven, de Confluence-documentatie van het VHP is uitleg, geen ontwerp; sommige functies voert de applicatie zelf uit, op onze manier. **Eigen processen** (aanleiding, controle, taak, inspectietype, actiepunt, waarnemingen) vrij modelleren; **op de grens** (vastgesteld feit, belanghebbende, locatie, rechtsbrononderdeel, stuk, maatregelendossier, publieke schade, hersteldossier) de VHP-term en -codelijst volgen (`dct:type` naar `vhp.ttl`, VHP-id als `adms:Identifier`), elk verplicht veld uit `analyse/bronnen/vhp/velden.md` invulbaar, en in `bespreking.md` §6 een subsectie *Doorgifte aan het VHP*; **VHP-domein** (handhavingsbeslissing, sanctiedossier, kennisgeving, recidive) enkel via de VHP-identificator, niet nabouwen. Geen eigen term of codelijst voor iets wat het VHP al heeft, tenzij beslist in het beslisdocument |
| Validatie | `mcp__ld-vocab__validate_file` (§5) |
| Bronbestanden | in `source/`, Turtle als `.trig` (§4); vertrouwelijke bronnen (persoonsgegevens, dossiers) nooit in git |
| Fictieve gegevens | Het project is publiek. **Nergens een echte overtreder, gecontroleerd bedrijf, persoon of echt dossier**: niet in voorbeelden, use cases, werkdocumenten, diagrammen, commitboodschappen of herkenbaar via een omschrijving (sector + gemeente, een incident in het nieuws, coördinaten van een bedrijfsterrein). Ook geen namen van collega's. Datavoorbeelden zijn verzonnen: namen met *Voorbeeld* of *Fictief* (`Voorbeeldbedrijf NV`, `Voorbeeldstraat 1`, `Jan Voorbeeld`), ondernemings- en rijksregisternummers met een ongeldig controlegetal (`0000.000.000`), locaties die niet bij een bestaande exploitatie liggen. Wie materiaal van de business overneemt, haalt er zulke gegevens eerst uit. Controle: `python3 scripts/controle_gevoelige_gegevens.py` (git-hooks, Jenkins en de Claude Code-hook draaien ze automatisch, §6) |

---

## §3 — Repository-structuur

| Pad | Rol |
|---|---|
| `src/main/input/<casus>/` | Eén directory per use case (`usecase.md`) en het datavoorbeeld dat erbij hoort. Een use case in de keten begint met een blok `begin`/`eind` (toestanden, `start: true` als hij zonder voorafgaande toestand kan beginnen): de bron van de toestanden in `analyse/use-cases.md`, waar alleen de betekenis en het rustpunt met de hand staan. Nummers: 01–39 de keten, 7x rapportering, 8x beheer, 9x ondersteunend |
| `analyse/beslisdocument.md` | **De enige plaats voor open vragen en beslissingen van de analyse** (skill `decision-document`): per punt een voorstel, gegroepeerd naar wie beslist. Werkdocumenten en use cases verwijzen naar een punt (bv. *beslisdocument, A3*) en bevatten zelf geen vragen of TODO's. Architectuurbeslissingen van het ontwikkelteam staan niet hier maar als ADR in `architectuur/adr/` |
| `architectuur/` | Werk van het ontwikkelteam aan de applicatiearchitectuur (werkwijze in `architectuur/README.md`): `platform.md` (wat vastligt), `onderzoek/` (onderzoeksnota's), `workshops/NN-…/` (pre-read, verslag, addenda), `adr/` (beslissingen), `diagrammen/` (C4, toestanden, sequenties, Mermaid), `plaat/` (overzichtsplaat). Wordt niet gepubliceerd; nooit secrets of Vault-waarden. **Raakvlakken:** elke ADR zegt in haar blok `raakt` welke use cases, toestanden, voorzieningen en punten uit het beslisdocument ze raakt; `architectuur/scripts/raakvlakken.py` (hook van Claude Code en pre-commit) meldt bij een wijziging aan de ene kant wat ze aan de andere kant raakt. Meldt het een raakvlak, stel dan voor het in de beschrijving van de PR te vermelden en iemand van de andere kant (FA's of ontwikkelteam) te laten meelezen; een ADR waarvan een aanname niet meer klopt, krijgt de status *te herzien* |
| `analyse/*.md` | Werkdocumenten: `use-cases.md`, `validatie-use-cases.md` (samenvatting om met de business te valideren), `regelgevend-kader.md`, `thesaurus-voorstel.md`, `vhp-afstemming.md` (stand van zaken, geen vragenlijsten) |
| `analyse/releaseplan.yml` | Het releaseplan (**voorstel**, beslisdocument A16): per release welke use cases (of welk deel, als deelverzameling van hun toestanden) opgeleverd worden, voor de `pilot` of voor `iedereen`. De eenheid is de use case; de volgorde is de prioriteit en ook de volgorde van validatie. **Elke release is bruikbaar**: wat ze start, kan ze tot een rustpunt brengen (controle per groep). Voorzieningen (V01, …: technisch of operationeel) staan bovenaan, met de use cases die erop steunen; ze komen ten laatste in de release waarin zo'n use case er een eerste keer om vraagt. Vertrekpunt: de Gliffy-storymap in `analyse/bronnen/storymap/`, die niet meer bijgewerkt wordt. **Wie een use case toevoegt, splitst, hernummert of schrapt, of zijn toestanden wijzigt, past het releaseplan in dezelfde commit aan.** Controle: `.venv/bin/python docs/_hooks/releaseplan.py` |
| `src/main/resources/` | Thesaurus (`…/id/conceptscheme/inspectie_thesaurus/`), ontologieën en codelijsten: SSN/SOSA 2023 (+ uitlijningen sosa-prov, sosa-saref), PROV-O, P-PLAN, QUDT, OWL-Time, DCAT 3, DQV, ORG, LOCN, ADMS, Web Annotation, SKOS, DCTERMS, DC Elements 1.1, ELI 1.5 (`eu/europa/data/eli/ontology/`, van <http://data.europa.eu/eli/ontology>), CPSV-AP 3.2.0, AP Omgevingsvergunning (met alignering `ov-pplan-prov.ttl`), OSLO Dossier (`be/vlaanderen/data/ns/dossier/`, van <https://data.vlaanderen.be/ns/dossier.ttl>), RIEPR (`be/vlaanderen/omgeving/data/ns/riepr/`, kopie uit RIE-IEPR), CSOR, VLAREM-rubrieken, gewestelijke handhavingsprioriteiten; `ontologies/qudt-unit-register.ttl` (versoepeling van `qudt:Unit` voor CSOR-eenheden, R3; gaat op in `inspectie.ttl`) |
| `src/main/resources/be/vlaanderen/omgeving/data/id/rule/domain-range-subproperty.rules` | Jena-inferentieregels voor `validate_file` (`--rules`) |
| `src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/csor/parameteraspect/parameteraspect-uittreksel.nt` | Uittreksel uit het CSOR-register van parameteraspecten ([codelijst-csor-parameteraspect](https://github.com/milieuinfo/codelijst-csor-parameteraspect), vaste commit): alleen de parameteraspecten die de voorbeelden gebruiken; ontstaat zodra een voorbeeld er een gebruikt. Gegenereerd, niet met de hand bewerken (§5) |
| `scripts/csor_parameteraspect_uittreksel.py` | Maakt dat uittreksel opnieuw uit de voorbeelden (Python ≥ 3.9, geen extra pakketten) |
| `scripts/controle_gevoelige_gegevens.py` | Zoekt sporen van echte bedrijven, personen en dossiers (geldige KBO-, rijksregister- en rekeningnummers, e-mail, telefoon, adressen, rechtsvormen, aansprekingen, PV- en OMV-nummers, foto's en kantoorbestanden), ook in drawio en Gliffy. Bewuste uitzonderingen met reden in `scripts/gevoelige_gegevens_uitzonderingen.txt`; echte namen om op te letten in het lokale, gitignored `.gevoelige-termen.txt` |
| `.githooks/` | `pre-commit` en `commit-msg`: dezelfde controle op elke commit (activeren: §6) |
| `.claude/settings.json` | Hook van Claude Code: dezelfde controle na elke bewerking van een bestand |
| `analyse/bronnen/vhp/` | API-specificatie van het VHP (OpenAPI, release in `README.md`) en `scripts/vhp_codelijsten.py`, dat `src/main/resources/.../conceptscheme/vhp/vhp.ttl` (SKOS) en `velden.md` genereert — beide nooit met de hand wijzigen; bij een nieuwe release opnieuw ophalen en genereren |
| `src/main/cc/prefix/prefix.cc.ttl` | Prefixregister van prefix.cc voor `validate_file` (`getPrefixes.sh` om te vernieuwen) |
| `documentatie/datamodel/` | Fase 3: `odd-config.yml` en gegenereerde artefacten in `generated/` (§7) |
| `docs/`, `mkdocs.yml`, `overrides/` | Publicatie op <https://milieuinfo.github.io/inspectie/> (§8) |
| `Jenkinsfile.groovy` | Jenkins-build van de publicatie naar de branch `gh-pages` (§8) |
| `oslo-ld-kit/` | Git-subtree van de kit — niet hier wijzigen |
| `.claude/skills/` | Skills uit de kit, gekopieerd door `oslo-ld-kit/sync.py` (versie in `.oslo-ld-kit.json`) — niet hier wijzigen |
| `.claude/commands/nieuw-voorbeeld.md` | `/nieuw-voorbeeld`: start `new-example` met dit profiel |
| `.mcp.json` | MCP-server `ld-vocab`; jar in `tools/` (gitignored) |

Kopieën uit andere repo's (RIEPR, codelijsten) worden bijgewerkt door opnieuw te kopiëren uit de
bronrepo; noteer de herkomst in de commitboodschap.

Bestaande datavoorbeelden: nog geen.

---

## §4 — Bestandsset per voorbeeld

```
<naam>.ttl of .trig          primaire RDF-data
<naam>.mmd                   Mermaid-diagram (guide/diagrams.md)
README.md                    intent, bron, transformatie
bespreking.md                negen secties (guide/discussion-document.md)
opdracht.md                  optioneel: oefening (guide/exercise.md)
scripts/                     optioneel: transformatiescripts
source/                      optioneel: ontvangen brondata
alternatief/                 optioneel: tweede verdedigbare lezing (skill alternative-mapping)
```

De bulkvalidatie verwerkt alle `.ttl`-bestanden onder `src/main/input/` en slaat `.trig` over: een
ontvangen bronbestand in Turtle staat als `source/<naam>.trig`, een grote dataset als `.trig` met een
kleine `.ttl` als validatiesubset.

---

## §5 — Van voorbeelden naar ontologie

Elke `bespreking.md` vermeldt onder de modelleerkeuzes welke **nieuwe termen** (`insp:`) het
voorbeeld nodig had en waarom geen bestaande term volstond. Die lijst is de invoer voor fase 2. De
keuzes die een werkgroep of de business moet maken, gaan naar `analyse/beslisdocument.md` (skill
`decision-document`); een bespreking verwijst ernaar in plaats van zelf vragen te herhalen.

**Valideren** — één bestand: `mcp__ld-vocab__validate_file`. Alle voorbeelden in één keer:

```bash
java -jar tools/ld-mcp-vocab.jar validate --ontologies src/main/resources \
    --rules src/main/resources/be/vlaanderen/omgeving/data/id/rule/domain-range-subproperty.rules \
    --generate-shapes --shapes oslo-ld-kit/rules/ssn-sosa-rules.ttl \
    --prefix-registry src/main/cc/prefix/prefix.cc.ttl --extensions ttl src/main/input
```

**Parameteraspecten (CSOR).** Het volledige register is te groot om te laden; de validatie kent alleen
de parameteraspecten in het uittreksel. Gebruikt een voorbeeld een nieuw parameteraspect, draai dan
vóór de validatie `python3 scripts/csor_parameteraspect_uittreksel.py` en commit het uittreksel mee.
Het script haalt het register bij de commit in `REF` (herhaalbaar); `--ref main` neemt de recentste
versie, waarna `REF` wordt bijgewerkt. Een onbekend parameteraspect geeft een fout in het script en
een `[error] Unknown resource` in de validatie. Zoek parameteraspecten op in het register
(`skos:prefLabel`, bv. "Ni t (totaal in water): massaconcentratie"), niet in een lokale clone.

Alle `[error]`-meldingen worden opgelost vóór een commit; `[suspect]`-meldingen en SHACL-warnings
worden nagekeken en, als ze bewust blijven staan, vermeld in de bespreking. Na een nieuwe jar:
`/mcp` → `ld-vocab` → Reconnect.

---

## §6 — Opzet voor een nieuwe gebruiker

1. **Java 21 of later** (`java -version`).
2. `git clone` van dit project; kit en skills zitten erin.
3. **Validatieserver**: [`ld-mcp-vocab.jar`](https://github.com/milieuinfo/ld-mcp/releases/latest/download/ld-mcp-vocab.jar)
   opslaan als `tools/ld-mcp-vocab.jar`. Wie ld-mcp zelf bouwt, zet `LD_MCP_JAR` op
   `ld-mcp-vocab/target/ld-mcp-vocab.jar` of kopieert die jar naar `tools/`.
4. **Git-hooks** tegen echte gegevens (§2 *Fictieve gegevens*): `git config core.hooksPath .githooks`.
   Zet, wie met echte dossiers werkt, de namen van die bedrijven en personen in `.gevoelige-termen.txt`
   (één per regel, blijft lokaal): de controle houdt ze dan ook tegen.

**De kit bijwerken** (werkboom zonder openstaande wijzigingen):

```bash
git subtree pull --prefix oslo-ld-kit https://github.com/milieuinfo/oslo-ld-kit.git main --squash
python3 oslo-ld-kit/sync.py      # vereist Python ≥ 3.10
git add .claude/skills && git commit -m "oslo-ld-kit <versie>"
```

---

## §7 — Generatie met ODDToolkit (fase 3)

```
inspectie.ttl ──► ODDToolkit ──► schema.sql, Java, TypeScript, SHACL, diagrammen
```

Alles in `documentatie/datamodel/generated/` is een **gegenereerd artefact**: nooit met de hand
bewerken; wijzig de ontologie en genereer opnieuw. Configuratie in `documentatie/datamodel/odd-config.yml`
(op te stellen naar het model van RIE-IEPR), met de OWL-reasoner **uitgeschakeld**
(`adapters.ontology-reasoner.enabled: false`), anders hangt de generatie.

```bash
# bouwen (in de clone van oddtoolkit): ./mvnw package -DskipTests -q
java -jar tools/oddtoolkit.jar --generator=sql --config-file=documentatie/datamodel/odd-config.yml
```

---

## §8 — Publicatie

MkDocs Material met de huisstijl van OSLOthema-SSNSOSA-VL (`docs/assets/`, `docs/stylesheets/extra.css`,
`overrides/partials/`), gebouwd door Jenkins zoals SPieGeL (`Jenkinsfile.groovy`: `mkdocs build --strict`
in een Python-container via Artifactory, daarna push van `site/` naar `gh-pages`, enkel op `main`).

De hook `docs/_hooks/analyse.py` publiceert werkdocumenten uit `analyse/` onder Analyse (lijst `PAGES`
in de hook: bronbestand -> pagina); een nieuw werkdocument dat op de site moet, komt in die lijst en
in de `nav`. Gedeelde code van de hooks (repo, links naar GitHub) staat in `docs/_hooks/repo.py`.
De hook `docs/_hooks/releaseplan.py` toont `analyse/releaseplan.yml` als Analyse > Releaseplan, vult op de
site de toestanden, begin → eind en releases aan in `use-cases.md` en `validatie-use-cases.md`, en breekt
de build bij een use case zonder release of een release die niet bruikbaar is.
De hook `docs/_hooks/begrippen.py` toont de thesaurus op de pagina Begrippen (alfabetisch, anker per
slug) en breekt de build bij een begrip zonder definitie of bron, of met een `skos:broader`/`related`
naar een onbekend begrip. De hook `docs/_hooks/voorbeelden.py` maakt per directory `src/main/input/<casus>/` met een README een
pagina onder Datavoorbeelden: README, diagrammen (`*.mmd`), bespreking en Turtle. Niets kopiëren naar
`docs/`; relatieve links in README en bespreking worden links naar GitHub. Lokaal bekijken:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements-docs.txt
.venv/bin/mkdocs serve        # of: mkdocs build --strict, zoals Jenkins
```

Jenkins valideert de voorbeelden (nog) niet; valideren gebeurt vóór de commit (§5). Jenkins draait wel
eerst de controle op echte gegevens (§2 *Fictieve gegevens*), op elke branch: bij een treffer stopt de
build en wordt niets gepubliceerd. Een branch op GitHub is dan wel al publiek: de git-hooks (§6)
zijn de eigenlijke drempel.

---

## §9 — Gids

@oslo-ld-kit/guide/README.md
@oslo-ld-kit/guide/linked-data.md
@oslo-ld-kit/guide/ssn-sosa.md
@oslo-ld-kit/guide/patterns.md
@oslo-ld-kit/guide/discussion-document.md
@oslo-ld-kit/guide/diagrams.md
@oslo-ld-kit/guide/exercise.md
