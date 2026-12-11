"""MkDocs-hook: toont de thesaurus (SKOS) op de pagina Begrippen.

Bron: `src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/inspectie_thesaurus/
inspectie_thesaurus.ttl`. Niets wordt naar `docs/` gekopieerd. De hook voegt onderaan
`begrippen/index.md` de begrippen toe, alfabetisch en gegroepeerd per beginletter, elk met een
anker op de slug van zijn IRI, zodat andere pagina's ernaar kunnen linken
(`begrippen/index.md#<slug>`).

Controles (een fout breekt `mkdocs build --strict`): elk begrip heeft een voorkeursterm en een
definitie in het Nederlands en een bron (`dc:source` als tekst, `dct:source` als IRI; een tekst in
`dct:source` is een fout), elke `skos:broader`/`skos:related` wijst naar een
begrip in de thesaurus, en elke `skos:exactMatch`/`broadMatch`/`narrowMatch`/`relatedMatch` naar het
Vlaams Handhavingsplatform wijst naar een waarde in de gegenereerde codelijsten (`vhp/vhp.ttl`).
`skos:closeMatch` wordt niet gebruikt (beslisdocument, D2) en is een fout.
Een opgeheven begrip (`owl:deprecated true`) krijgt de vermelding *opgeheven*, zijn
`skos:historyNote` en een link naar het begrip dat het vervangt (`dct:isReplacedBy`, dat ook naar
een begrip in de thesaurus moet wijzen).
"""

import logging
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DC, DCTERMS, OWL, RDF, SKOS

log = logging.getLogger("mkdocs.hooks.begrippen")

ROOT = Path(__file__).resolve().parents[2]
SOURCE = (ROOT / "src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme"
          / "inspectie_thesaurus/inspectie_thesaurus.ttl")
VHP = SOURCE.parents[1] / "vhp/vhp.ttl"
VHP_CONCEPT = "https://data.omgeving.vlaanderen.be/id/concept/vhp_"
MATCHES = ((SKOS.exactMatch, "gelijk aan"), (SKOS.broadMatch, "ruimer in het VHP:"),
           (SKOS.narrowMatch, "enger in het VHP:"), (SKOS.relatedMatch, "verwant aan"))
REPO_URL = "https://github.com/milieuinfo/inspectie"
SCHEME = URIRef("https://data.omgeving.vlaanderen.be/id/conceptscheme/inspectie_thesaurus")
CONCEPT = Namespace("https://data.omgeving.vlaanderen.be/id/concept/inspectie_thesaurus/")
PAGE = "begrippen/index.md"


def _nl(graph, subject, prop):
    """Alle waarden in het Nederlands (of zonder taal), gesorteerd."""
    values = [str(o) for o in graph.objects(subject, prop)
              if getattr(o, "language", None) in (None, "nl")]
    return sorted(values, key=str.casefold)


def _slug(iri):
    return str(iri).rsplit("/", 1)[-1]


def _concepts(graph):
    concepts = {}
    for c in set(graph.subjects(SKOS.inScheme, SCHEME)) | set(graph.subjects(SKOS.topConceptOf, SCHEME)):
        if (c, RDF.type, SKOS.Concept) not in graph:
            continue
        labels = _nl(graph, c, SKOS.prefLabel)
        concepts[c] = labels[0] if labels else _slug(c)
    return concepts


def _check(graph, concepts):
    for c, label in concepts.items():
        if not str(c).startswith(str(CONCEPT)):
            log.error("Begrip %s staat niet onder %s", c, CONCEPT)
        if not _nl(graph, c, SKOS.prefLabel):
            log.error("Begrip %s heeft geen skos:prefLabel in het Nederlands", c)
        if len(_nl(graph, c, SKOS.prefLabel)) > 1:
            log.error("Begrip %s heeft meer dan één skos:prefLabel in het Nederlands", c)
        if not _nl(graph, c, SKOS.definition):
            log.error("Begrip '%s' heeft geen skos:definition", label)
        if not list(graph.objects(c, DC.source)) and not list(graph.objects(c, DCTERMS.source)):
            log.error("Begrip '%s' heeft geen bron (dc:source of dct:source)", label)
        for s in graph.objects(c, DCTERMS.source):
            if not isinstance(s, URIRef):
                log.error("Begrip '%s': dct:source '%s' is geen IRI; een bron als tekst hoort in dc:source",
                          label, s)
        for prop in (SKOS.broader, SKOS.narrower, SKOS.related, DCTERMS.isReplacedBy):
            for target in graph.objects(c, prop):
                if target not in concepts:
                    log.error("Begrip '%s': %s wijst naar %s, dat niet in de thesaurus staat",
                              label, graph.namespace_manager.qname(prop), target)
        for target in graph.objects(c, SKOS.closeMatch):
            log.error("Begrip '%s': skos:closeMatch naar %s; gebruik exact-, broad-, narrow- of relatedMatch "
                      "(beslisdocument, D2)", label, target)
        for prop, _ in MATCHES:
            for target in graph.objects(c, prop):
                if str(target).startswith(VHP_CONCEPT) and (target, RDF.type, SKOS.Concept) not in graph:
                    log.error("Begrip '%s': %s wijst naar %s, dat niet in de VHP-codelijsten staat",
                              label, graph.namespace_manager.qname(prop), target)


def _link(concepts, iri):
    return f"[{concepts[iri]}](#{_slug(iri)})" if iri in concepts else f"<{iri}>"


def _entry(graph, concepts, c):
    label = concepts[c]
    lines = [f"#### {label} {{ #{_slug(c)} }}", ""]
    if (c, OWL.deprecated, Literal(True)) in graph:
        replaced = sorted((_link(concepts, r) for r in graph.objects(c, DCTERMS.isReplacedBy)), key=str.casefold)
        note = f" Vervangen door {', '.join(replaced)}." if replaced else ""
        lines += [f"*Opgeheven begrip.*{note}", ""]
    for text in _nl(graph, c, SKOS.definition):
        lines += [text, ""]
    rows = []

    def row(name, values):
        if values:
            rows.append(f"| {name} | {' · '.join(v.replace('|', chr(92) + '|') for v in values)} |")

    row("Synoniemen", _nl(graph, c, SKOS.altLabel))
    row("Afbakening", _nl(graph, c, SKOS.scopeNote))
    row("Voorbeeld", _nl(graph, c, SKOS.example))
    row("Geschiedenis", _nl(graph, c, SKOS.historyNote))
    row("Breder", sorted((_link(concepts, b) for b in graph.objects(c, SKOS.broader)), key=str.casefold))
    narrower = set(graph.objects(c, SKOS.narrower)) | set(graph.subjects(SKOS.broader, c))
    row("Enger", sorted((_link(concepts, n) for n in narrower), key=str.casefold))
    related = set(graph.objects(c, SKOS.related)) | set(graph.subjects(SKOS.related, c))
    row("Verwant", sorted((_link(concepts, r) for r in related), key=str.casefold))
    vhp = []
    for prop, relation in MATCHES:
        for target in sorted(graph.objects(c, prop)):
            if not str(target).startswith(VHP_CONCEPT):
                continue
            scheme = next(graph.objects(target, SKOS.inScheme), None)
            name = next(iter(_nl(graph, scheme, SKOS.prefLabel)), "") if scheme else ""
            notation = next(graph.objects(target, SKOS.notation), target)
            vhp.append(f"{relation} `{notation}` ({name.removeprefix('VHP: ')})")
    row("In het VHP", vhp)
    texts = sorted(str(s) for s in graph.objects(c, DC.source))
    links = sorted(f"[ELI]({s})" if "/eli/" in str(s) else f"<{s}>"
                   for s in graph.objects(c, DCTERMS.source) if isinstance(s, URIRef))
    row("Bron", [" ".join(texts + links)] if texts or links else [])
    row("IRI", [f"`{c}`"])
    if rows:
        lines += ["| | |", "|---|---|", *rows, ""]
    return "\n".join(lines)


def _render(graph):
    concepts = _concepts(graph)
    _check(graph, concepts)
    source = f"{REPO_URL}/blob/main/{SOURCE.relative_to(ROOT).as_posix()}"
    if not concepts:
        return ('\n!!! info "Nog geen begrippen"\n    De thesaurus wordt gevuld vanuit de '
                f"business-analyse. Bron: [`{SOURCE.name}`]({source}).\n")
    out = [f"\n*{len(concepts)} begrippen. Bron: [`{SOURCE.name}`]({source}).*\n"]
    letter = None
    for c in sorted(concepts, key=lambda c: concepts[c].casefold()):
        first = concepts[c][:1].upper()
        if first != letter:
            letter = first
            out.append(f"### {letter}\n")
        out.append(_entry(graph, concepts, c))
    return "\n".join(out) + "\n"


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != PAGE:
        return markdown
    graph = Graph()
    graph.parse(SOURCE, format="turtle")
    graph.parse(VHP, format="turtle")  # enkel voor de labels en de controle van de VHP-verwijzingen
    return markdown + _render(graph)
