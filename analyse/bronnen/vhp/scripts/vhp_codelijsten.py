"""Zet de API-specificatie van het Vlaams Handhavingsplatform (VHP) om naar codelijsten en een veldenlijst.

Invoer: `analyse/bronnen/vhp/dossier-module.yaml` (OpenAPI 3, zoals opgehaald, zie README).
Uitvoer, reproduceerbaar (dezelfde invoer geeft dezelfde bestanden):

- `src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/vhp/vhp.ttl`: per enum van de
  API die de inspectie-applicatie nodig heeft een SKOS-conceptschema in de eigen namespace (R10: geen
  IRI's in andermans namespace). Het begrip heeft de enumwaarde als `skos:notation` en als laatste
  deel van de IRI; het label is de enumwaarde in kleine letters (enkel spelling gecorrigeerd, zie
  SPELLING). Definities worden niet verzonnen: de API geeft er geen.
- `analyse/bronnen/vhp/velden.md`: de velden van de payloads die de applicatie naar het VHP stuurt,
  met verplicht/optioneel, type en codelijst.

Gebruik (PyYAML, zit in de omgeving van MkDocs):

    .venv/bin/python analyse/bronnen/vhp/scripts/vhp_codelijsten.py
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]
SPEC = ROOT / "analyse/bronnen/vhp/dossier-module.yaml"
SPEC_URL = "https://handhaving.api.test-vlaanderen.be/docs/dossier-module.yaml"
TTL = ROOT / "src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/vhp/vhp.ttl"
VELDEN = ROOT / "analyse/bronnen/vhp/velden.md"

SCHEME_BASE = "https://data.omgeving.vlaanderen.be/id/conceptscheme/"
CONCEPT_BASE = "https://data.omgeving.vlaanderen.be/id/concept/"

# Enums op de grens tussen de inspectie-applicatie en het VHP: vaststellingen en maatregelen/herstel.
ENUMS = [
    # vaststellingen
    "VastgesteldFeitSoortEnum",
    "StukSoortEnum",
    "TypeBestuursdocumentEnumV3",
    "TypePvEnum",
    "TypeRechtsbrononderdeelEnum",
    "TypeWetgevingDocumentEnum",
    "NatuurlijkPersoonAnderIdentificatienummerTypeEnum",
    "RechtspersoonAnderIdentificatienummerTypeEnum",
    # maatregelen en herstel
    "SoortMaatregelEnum",
    "SoortVervolgstapEnum",
    "HerstelOfBeveiliging",
    "HersteldossierBeslissingTypeEnum",
    "HersteldossierBeslissingsinstantieEnum",
    "BeroepsbeslissingsinstantieEnum",
    "BevestigingOfAanpassingEnum",
    "RechtbankTypeEnum",
    "RegresOfRetentieEnum",
    # handhavingsbeslissing (VHP-domein: de applicatie leest ze, beslisdocument D6, 10/12/2026)
    "TypeSepotEnum",
]

# Lijsten die de API niet als enum geeft, maar als keuze tussen eigenschappen van één object
# (oneOf-stijl) of als deel van een pad. Naam van de lijst -> (bron, beschrijving).
DERIVED = {
    "PubliekeSchadeBeslissingType": "eigenschappen van PostPubliekeSchadeBeslissingDtoV2",
    "HandhavingsbeslissingType": "eigenschappen van PostHandhavingsbeslissingDto",
    "VastgesteldFeitBetrokkene": "paden /aansluiter/v*/vastgestelde-feiten/{vastgesteldFeitId}/<rol>",
}

# Payloads die de applicatie naar het VHP stuurt (POST), in de volgorde van de keten.
PAYLOADS = [
    ("Vaststellingen", [
        "PostHandhavingsdossierDto",
        "PostVastgesteldFeitDto",
        "PostBelanghebbendeDto",
        "BelanghebbendeIdDto",
        "AndereBelanghebbendeIdDto",
        "PostLocatieDto",
        "PostRechtsbrononderdeelDto",
        "PostStukDtoV4",
        "PostVastgesteldFeitStukDto",
    ]),
    ("Maatregelen en herstel", [
        "PostMaatregelendossierDto",
        "PostPubliekeSchadeDto",
        "PostPubliekeSchadeBeslissingDtoV2",
        "PostVervolgstapDto",
        "PutUitvoerbaarTeWaarmerkenDto",
        "PostHersteldossierDtoV2",
        "PostHersteldossierBeslissingDto",
        "PostHersteldossierStukDto",
    ]),
]

# Enkel spelling: koppeltekens, trema's, apostrof. Geen andere woorden.
SPELLING = {
    "proces verbaal": "proces-verbaal",
    "geintegreerde": "geïntegreerde",
    "notariele": "notariële",
    "gecoordineerde": "gecoördineerde",
    "s konings": "'s Konings",
    "pv van verhoor": "pv van verhoor",
    "e id": "eID",
    "btw nummer": "btw-nummer",
    "vop nummer": "VOP-nummer",
    "vlaamse herstelraad": "Vlaamse Herstelraad",
    "vlaamse regering": "Vlaamse Regering",
    "vlaams nederlandse scheldecommissie": "Vlaams-Nederlandse Scheldecommissie",
    "brusselse hoofdstedelijke parlement": "Brusselse Hoofdstedelijke Parlement",
    "raad van state": "Raad van State",
    "hof van beroep": "hof van beroep",
    "riziv": "RIZIV",
    "comite": "comité",
    "administrateur generaal": "administrateur-generaal",
    "secretaris generaal": "secretaris-generaal",
    "inspecteur generaal": "inspecteur-generaal",
    "niet uitvoering": "niet-uitvoering",
    "om": "OM",
}


def snake(name):
    name = re.sub(r"(Enum)?(V\d+)?$", "", name)
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def label(value):
    if not value.isupper():  # eigenschapsnaam (camelCase) of padsegment (met koppeltekens)
        value = re.sub(r"(?<=[a-z])(?=[A-Z0-9])|(?<=[0-9])(?=[A-Za-z])", "_", value).replace("-", "_")
    text = value.lower().replace("_", " ")
    for wrong, right in SPELLING.items():
        text = re.sub(rf"\b{re.escape(wrong)}\b", right, text)
    return text


def ref(o):
    return o["$ref"].rsplit("/", 1)[-1] if isinstance(o, dict) and "$ref" in o else None


def usages(schemas, enum):
    """Waar een enum gebruikt wordt bij het aanleveren: <schema>.<eigenschap>, zonder de Get-,
    Put- en Patch-schema's (die herhalen de Post-schema's)."""
    found = []
    for name, sc in schemas.items():
        if name.startswith(("Get", "Put", "Patch")):
            continue
        for prop, pv in (sc.get("properties") or {}).items():
            target = ref(pv) or ref(pv.get("items", {}))
            if target == enum:
                found.append(f"{name}.{prop}")
    return sorted(found)


def derived_values(spec, name):
    """(notatie, label) per keuze. Een rol krijgt als label het enkelvoud uit de samenvatting van
    de API ("Voeg een vermoedelijke overtreder toe aan een vastgesteld feit")."""
    schemas = spec["components"]["schemas"]
    if name == "PubliekeSchadeBeslissingType":
        return [(p, label(p)) for p in schemas["PostPubliekeSchadeBeslissingDtoV2"]["properties"]]
    if name == "HandhavingsbeslissingType":
        return [(p, label(p)) for p in schemas["PostHandhavingsbeslissingDto"]["properties"]]
    if name == "VastgesteldFeitBetrokkene":
        roles = {}
        for path, ops in spec["paths"].items():
            m = re.fullmatch(r"/aansluiter/v\d+/vastgestelde-feiten/\{vastgesteldFeitId\}/([a-z-]+)", path)
            post = ops.get("post") if m else None
            if not post or m.group(1) in ("locaties", "rechtsbrononderdelen", "stukken"):
                continue
            s = re.match(r"Voeg een (.+?) toe", post.get("summary", ""))
            roles.setdefault(m.group(1), s.group(1) if s else label(m.group(1)))
        return list(roles.items())
    raise KeyError(name)


def turtle_string(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def scheme_block(slug, title, definition, note, values):
    """values: (notatie, label) per begrip; de notatie is ook het laatste deel van de IRI."""
    scheme = f"<{SCHEME_BASE}{slug}>"
    concepts = [f"<{CONCEPT_BASE}{slug}/{v}>" for v, _ in values]
    lines = [
        f"{scheme} a skos:ConceptScheme , owl:Ontology ;",
        f"    skos:prefLabel {turtle_string(title)}@nl ;",
        f"    skos:definition {turtle_string(definition)}@nl ;",
    ]
    if note:
        lines.append(f"    skos:scopeNote {turtle_string(note)}@nl ;")
    lines += [
        f"    dct:source <{SPEC_URL}> ;",
        f"    owl:versionInfo {turtle_string(RELEASE)} ;",
        "    skos:hasTopConcept " + " ,\n        ".join(concepts) + " .",
        "",
    ]
    for (v, text), c in zip(values, concepts):
        lines += [
            f"{c} a skos:Concept ;",
            f"    skos:notation {turtle_string(v)} ;",
            f"    skos:prefLabel {turtle_string(text)}@nl ;",
            f"    skos:inScheme {scheme} ;",
            f"    skos:topConceptOf {scheme} .",
            "",
        ]
    return lines


def write_turtle(spec):
    schemas = spec["components"]["schemas"]
    out = [
        "# Codelijsten van het Vlaams Handhavingsplatform (VHP), GEGENEREERD: niet met de hand wijzigen.",
        "# Bron: analyse/bronnen/vhp/dossier-module.yaml (OpenAPI van de dossier-module,",
        f"# release {RELEASE}); script: analyse/bronnen/vhp/scripts/vhp_codelijsten.py.",
        "#",
        "# Het VHP publiceert geen RDF. Deze lijsten staan daarom in de eigen namespace (R10), met de",
        "# enumwaarde van de API als skos:notation: die waarde gaat in de payload naar het VHP. Labels",
        "# zijn de enumwaarde in kleine letters (enkel spelling gecorrigeerd); de API geeft geen",
        "# definities, dus deze lijsten ook niet. De betekenis staat in de regelgeving: zie de",
        "# skos:exactMatch/closeMatch vanuit de thesaurus (inspectie_thesaurus.ttl).",
        "",
        "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
        "@prefix dct:  <http://purl.org/dc/terms/> .",
        "@prefix owl:  <http://www.w3.org/2002/07/owl#> .",
        "",
    ]
    for enum in ENUMS:
        values = [(v, label(v)) for v in schemas[enum]["enum"]]
        slug = "vhp_" + snake(enum)
        used = usages(schemas, enum)
        note = ("Gebruikt in " + ", ".join(used) + ".") if used else None
        out += [f"# --- {enum} " + "-" * max(0, 90 - len(enum)), ""]
        out += scheme_block(slug, f"VHP: {enum}",
                            f"Waarden van {enum} in de API van het Vlaams Handhavingsplatform.",
                            note, values)
    for name, source in DERIVED.items():
        values = derived_values(spec, name)
        slug = "vhp_" + snake(name)
        out += [f"# --- {name} (afgeleid) " + "-" * max(0, 80 - len(name)), ""]
        out += scheme_block(slug, f"VHP: {name}",
                            f"Keuzes die de API van het Vlaams Handhavingsplatform geeft als {source}; "
                            "geen enum in de API, de notatie is de naam van de eigenschap of het padsegment.",
                            None, values)
    TTL.parent.mkdir(parents=True, exist_ok=True)
    TTL.write_text("\n".join(out), encoding="utf-8")


def type_of(pv, schemas):
    r = ref(pv)
    if r:
        sc = schemas[r]
        if "enum" in sc:
            return f"codelijst `{r}`"
        return f"`{r}`"
    t = pv.get("type", "")
    if t == "array":
        return f"lijst van {type_of(pv.get('items', {}), schemas)}"
    if "format" in pv:
        t += f" ({pv['format']})"
    return t


def field_rows(name, schemas, prefix="", depth=0, seen=()):
    sc = schemas[name]
    req = set(sc.get("required") or [])
    rows = []
    for prop, pv in (sc.get("properties") or {}).items():
        path = f"{prefix}{prop}"
        rows.append(f"| `{path}` | {'ja' if prop in req else ''} | {type_of(pv, schemas)} |")
        target = ref(pv) or ref(pv.get("items", {}) if isinstance(pv, dict) else {})
        if target and "enum" not in schemas[target] and depth < 2 and target not in seen:
            rows += field_rows(target, schemas, f"{path}.", depth + 1, seen + (name,))
    return rows


def endpoints_for(spec, schema):
    eps = []
    for path, ops in spec["paths"].items():
        for method, op in ops.items():
            if not isinstance(op, dict):
                continue
            for c in op.get("requestBody", {}).get("content", {}).values():
                s = c.get("schema", {})
                if ref(s) == schema or ref(s.get("items", {})) == schema:
                    eps.append(f"`{method.upper()} {path}`")
                for p in (s.get("properties") or {}).values():
                    if ref(p) == schema:
                        eps.append(f"`{method.upper()} {path}`")
    return sorted(set(eps))


def write_velden(spec):
    schemas = spec["components"]["schemas"]
    out = [
        "# VHP: velden die de inspectie-applicatie doorgeeft",
        "",
        "*Gegenereerd door [`scripts/vhp_codelijsten.py`](scripts/vhp_codelijsten.py) uit de "
        f"OpenAPI van de dossier-module (release {RELEASE}); niet met de hand wijzigen.*",
        "",
        "Per payload die de applicatie naar het VHP stuurt: elk veld, of het verplicht is (*ja*) en "
        "zijn type. Een codelijst staat als SKOS in `vhp.ttl`. Geneste objecten staan met hun pad "
        "(tot twee niveaus diep). Wat hier verplicht is, moet de applicatie kunnen invullen; de "
        "afstemming met de thesaurus staat in [`vhp-afstemming.md`](../../vhp-afstemming.md).",
        "",
    ]
    for group, names in PAYLOADS:
        out += [f"## {group}", ""]
        for name in names:
            eps = endpoints_for(spec, name)
            out += [f"### {name}", ""]
            if eps:
                out += ["Gebruikt in " + ", ".join(eps) + ".", ""]
            out += ["| Veld | Verplicht | Type |", "|---|---|---|", *field_rows(name, schemas), ""]
    VELDEN.write_text("\n".join(out), encoding="utf-8")


def main():
    global RELEASE
    spec = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    RELEASE = str(spec["info"]["version"])
    missing = [e for e in ENUMS if e not in spec["components"]["schemas"]]
    if missing:
        sys.exit(f"Enums niet meer in de specificatie: {', '.join(missing)}")
    write_turtle(spec)
    write_velden(spec)
    print(f"{TTL.relative_to(ROOT)} en {VELDEN.relative_to(ROOT)} geschreven (release {RELEASE})")


RELEASE = ""

if __name__ == "__main__":
    main()
