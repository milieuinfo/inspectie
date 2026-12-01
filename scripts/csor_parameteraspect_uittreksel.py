#!/usr/bin/env python3
"""Uittreksel uit het CSOR-register van parameteraspecten voor de validatie van de datavoorbeelden.

Het volledige register (milieuinfo/codelijst-csor-parameteraspect, ~16 MB N-Triples) is te groot om
bij de ontologieën te laden. Dit script neemt alleen de parameteraspecten die de datavoorbeelden
gebruiken, zodat `validate_file` hun IRI's kent en hun type (csor:ParameterAspect) meeneemt.

Werkwijze:
  1. zoek in alle .ttl-bestanden onder src/main/input/ de IRI's van parameteraspecten, voluit
     (<https://data.omgeving.vlaanderen.be/id/concept/csor/parameteraspect/PAS_…>) of met een prefix
     die naar die namespace wijst;
  2. haal het register op bij een vaste commit (herhaalbaar) en neem elk triple met zo'n
     parameteraspect als subject;
  3. schrijf ze gesorteerd als N-Triples, met de herkomst in de kop.

Een gebruikt parameteraspect dat niet in het register staat, is een fout (exit 1).

Gebruik (vanuit de root van het project):
    python3 scripts/csor_parameteraspect_uittreksel.py            # vaste commit hieronder
    python3 scripts/csor_parameteraspect_uittreksel.py --ref main # recentste versie van het register
    python3 scripts/csor_parameteraspect_uittreksel.py --bron pad/naar/parameteraspect.nt

Na een nieuw parameteraspect in een voorbeeld: script opnieuw draaien en het uittreksel committen.
Na --ref: neem de getoonde commit over in REF hieronder, zodat de volgende run dezelfde versie neemt.
"""

import argparse
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

REPO = "milieuinfo/codelijst-csor-parameteraspect"
REF = "fa5e334183a37e01def43e64592a63aaf69cfc66"  # main op 2026-12-01
PAD_IN_REPO = ("src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/csor/"
               "parameteraspect/parameteraspect.nt")
NS = "https://data.omgeving.vlaanderen.be/id/concept/csor/parameteraspect/"

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "src/main/input"
UIT = (ROOT / "src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/csor/parameteraspect/"
       "parameteraspect-uittreksel.nt")

PREFIX_RE = re.compile(r"@prefix\s+([\w-]*):\s*<([^>]*)>", re.IGNORECASE)
SPARQL_PREFIX_RE = re.compile(r"^\s*PREFIX\s+([\w-]*):\s*<([^>]*)>", re.IGNORECASE | re.MULTILINE)
LOKAAL = r"(PAS_\d+)"


def gebruikte_parameteraspecten():
    """IRI's van parameteraspecten in de voorbeelden, met de bestanden waarin ze staan."""
    gevonden = {}
    for bestand in sorted(INPUT.rglob("*.ttl")):
        tekst = bestand.read_text(encoding="utf-8")
        lokaal = set(re.findall(re.escape(NS) + LOKAAL + r">", tekst))
        prefixen = [p for p, ns in PREFIX_RE.findall(tekst) + SPARQL_PREFIX_RE.findall(tekst) if ns == NS]
        for prefix in prefixen:
            lokaal |= set(re.findall(r"(?<![\w:-])" + re.escape(prefix) + ":" + LOKAAL + r"\b", tekst))
        for naam in lokaal:
            gevonden.setdefault(NS + naam, set()).add(bestand.relative_to(ROOT).as_posix())
    return gevonden


def lees_register(bron, ref):
    if bron:
        return Path(bron).read_text(encoding="utf-8"), "lokaal bestand " + Path(bron).name
    if not re.fullmatch(r"[0-9a-f]{40}", ref):
        uit = subprocess.run(["git", "ls-remote", "https://github.com/%s.git" % REPO, ref],
                             capture_output=True, text=True, check=True).stdout.split()
        if not uit:
            sys.exit("ref %s niet gevonden in %s" % (ref, REPO))
        print("%s = commit %s (neem die over in REF)" % (ref, uit[0]))
        ref = uit[0]
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (REPO, ref, PAD_IN_REPO)
    with urllib.request.urlopen(url) as antwoord:
        return antwoord.read().decode("utf-8"), url


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ref", default=REF, help="commit, tak of tag van %s (standaard de vaste commit)" % REPO)
    parser.add_argument("--bron", help="lokaal parameteraspect.nt in plaats van GitHub")
    args = parser.parse_args()

    gebruikt = gebruikte_parameteraspecten()
    if not gebruikt:
        print("geen parameteraspecten gebruikt in %s; geen uittreksel geschreven" % INPUT.relative_to(ROOT))
        return 0

    register, herkomst = lees_register(args.bron, args.ref)
    triples = sorted({regel.strip() for regel in register.splitlines()
                      if regel.startswith("<") and regel.split(" ", 1)[0][1:-1] in gebruikt})

    ontbrekend = sorted(iri for iri in gebruikt if not any(t.startswith("<%s> " % iri) for t in triples))
    if ontbrekend:
        for iri in ontbrekend:
            print("FOUT: %s staat niet in het register (gebruikt in %s)" % (iri, ", ".join(sorted(gebruikt[iri]))))
        return 1

    kop = ["# Uittreksel uit het CSOR-register van parameteraspecten: alleen wat de datavoorbeelden gebruiken.",
           "# Gegenereerd door scripts/csor_parameteraspect_uittreksel.py; niet met de hand bewerken.",
           "# Bron: %s" % herkomst,
           "# Parameteraspecten (%d): %s" % (len(gebruikt), " ".join(sorted(i[len(NS):] for i in gebruikt)))]
    UIT.parent.mkdir(parents=True, exist_ok=True)
    UIT.write_text("\n".join(kop + triples) + "\n", encoding="utf-8")
    print("%d triples voor %d parameteraspecten -> %s" % (len(triples), len(gebruikt), UIT.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
