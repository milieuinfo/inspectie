# Use case 1: geplande milieu-inspectie bij een galvanisatiebedrijf

Een toezichthouder van een Vlaamse inspectiedienst controleert op 10 maart 2026 de lozing van
bedrijfsafvalwater bij een (fictief) galvanisatiebedrijf. Het labo meet 1,84 mg/L nikkel tegenover
een vergunde grenswaarde van 0,5 mg/L. Het datavoorbeeld beschrijft die ene controle met haar
metingen, staal, analyses en vaststellingen, en de stukken van de opvolging tot en met de
sanctiebeslissing.

## Bron

Een geconstrueerde use case: [`source/use_case_1.md`](source/use_case_1.md). Het verloop volgt het
Kaderdecreet Vlaamse Handhaving van 14 juli 2023 (KVH) en titel XVI *Milieuhandhaving* van het DABM.
**Bedrijf, personen, plaatsen, nummers, meetwaarden en vergunningsvoorwaarden zijn fictief.**

## Transformatie

Geen: de Turtle is met de hand geschreven uit de use case.

## Mapping-keuzes

Drie lagen (R4), omdat de controle een plan met stappen volgt en elke uitvoering herleidbaar moet
zijn naar de stap en de rechtsgrond:

- **Planning** — het inspectietype *geplande controle van een lozing van bedrijfsafvalwater* als
  `p-plan:Plan`, met de stappen van voorbereiding, terreincontrole (T1–T9), labo-analyse,
  vrachtschatting en normtoets als `p-plan:Step` (en via `pplan-sosa.ttl` als `sosa:Procedure`).
- **Deployment** — de exploitatie volgens RIEPR (exploitant, exploitatielocatie, galvanisatielijn,
  waterzuivering, lozingspunt, debietmeter) en de inzet van de toezichthouder met pH-meter en camera.
- **Execution** — de controle als `prov:Activity` met deelactiviteiten; metingen en analyses als
  `sosa:Observation` op de lozing (patroon *Emission as feature of interest*), de staalname als
  `sosa:Sampling` met staal en tegenstaal; de dagvracht en de normtoetsen als afgeleide observaties
  (R7, R13); de gedragingen met hun kwalificatie uit de thesaurus; de stukken als `dossier:Stuk`
  in het inspectiedossier, met hun rechtsgrond als ELI-onderverdeling.

Eenheden uit CSOR (`csor-eenheid:`), parameters als CSOR-parameteraspect. Zie
[`bespreking.md`](bespreking.md) voor de keuzes en de open vragen.

## Diagram

[`use_case_1.mmd`](use_case_1.mmd): drie lagen (PLANNING, DEPLOYMENT, EXECUTION met DERIVATION). Het
diagram toont de kern: controle, metingen, staal, analyses, vracht en toets. De stukken van de
opvolging staan alleen in de Turtle.

## Uitvoerbestanden

| Bestand | Inhoud |
|---|---|
| `use_case_1.ttl` | het datavoorbeeld |
| `use_case_1.mmd` | Mermaid-diagram |
| `bespreking.md` | de negen secties van de bespreking |
| `source/use_case_1.md` | de use case |

## Gebruik

Valideren (vanuit de root van het project):

```bash
java -jar tools/ld-mcp-vocab.jar validate --ontologies src/main/resources \
    --rules src/main/resources/be/vlaanderen/omgeving/data/id/rule/domain-range-subproperty.rules \
    --generate-shapes --shapes oslo-ld-kit/rules/ssn-sosa-rules.ttl \
    --prefix-registry src/main/cc/prefix/prefix.cc.ttl --extensions ttl src/main/input/use_case_1
```

of in Claude Code: `mcp__ld-vocab__validate_file` met `src/main/input/use_case_1/use_case_1.ttl`.
