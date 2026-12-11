#!/usr/bin/env python3
"""Controle op gegevens van echte bedrijven, personen en dossiers.

Dit project is publiek (GitHub, GitHub Pages). Er mag niets in staan dat naar een echte overtreder,
een gecontroleerd bedrijf, een persoon of een echt inspectiedossier verwijst: datavoorbeelden zijn
fictief (CLAUDE.md, §2 *Fictieve gegevens*). Dit script zoekt naar sporen daarvan en stopt met
exitcode 1 als het iets vindt.

Wat het zoekt:
  kbo           ondernemingsnummer (KBO, ook als btw-nummer BE…) met een geldig controlegetal
  rrn           rijksregisternummer met een geldig controlegetal
  iban          Belgisch rekeningnummer (IBAN) met een geldig controlegetal
  email         e-mailadres, behalve op example.org/.com/.net
  telefoon      Belgisch telefoon- of gsm-nummer
  adres         straatnaam met huisnummer, of ", 9000 Gemeente"
  rechtsvorm    naam met een rechtsvorm (… NV, BV, BVBA, VZW, …)
  aanspreking   dhr./mevr./de heer/mevrouw gevolgd door een naam
  pv-nummer     notitienummer van het parket (AN.12.L1.012345/24) of OMV-projectnummer
  bestand       foto, pdf, kantoor- of mailbestand (niet te controleren: expliciet toestaan)
  lokaal        een term uit het lokale, niet gedeelde bestand .gevoelige-termen.txt

Fictief is toegestaan: een treffer die "Voorbeeld" of "Fictief" bevat (Voorbeeldbedrijf NV,
Voorbeeldstraat 1, Jan Voorbeeld) telt niet. Een fictief ondernemings- of rijksregisternummer
krijgt een ongeldig controlegetal (bv. 0000.000.000), dan telt het evenmin. Andere bewuste
uitzonderingen staan, met reden, in scripts/gevoelige_gegevens_uitzonderingen.txt.

Gebruik:
  python3 scripts/controle_gevoelige_gegevens.py              alle bestanden in git (en nieuwe)
  python3 scripts/controle_gevoelige_gegevens.py --staged     wat klaarstaat voor de commit
  python3 scripts/controle_gevoelige_gegevens.py --zonder-git alle bestanden op schijf (Jenkins)
  python3 scripts/controle_gevoelige_gegevens.py PAD …        enkel deze bestanden
  python3 scripts/controle_gevoelige_gegevens.py --bericht F  een commitboodschap (commit-msg-hook)
  python3 scripts/controle_gevoelige_gegevens.py --claude-hook  hook van Claude Code (JSON op stdin)

Python ≥ 3.9, geen extra pakketten.
"""
from __future__ import annotations

import base64
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UITZONDERINGEN = ROOT / "scripts" / "gevoelige_gegevens_uitzonderingen.txt"
LOKALE_TERMEN = ROOT / ".gevoelige-termen.txt"  # gitignored: echte namen blijven lokaal

# Niet gecontroleerd, met de reden. Een pad onder src/main/resources/ wordt alleen gecontroleerd
# als het van dit project zelf is (EIGEN_RESOURCES); de rest zijn kopieën van gepubliceerde
# vocabularia (OSLO, W3C, QUDT, RIEPR, VHP-codelijsten), die we hier niet wijzigen.
UITGESLOTEN = (
    ".git/",
    "oslo-ld-kit/",            # kit: eigen repo
    ".claude/skills/",         # kopie van de kit
    "analyse/bronnen/regelgeving/",  # publieke wetteksten (Codex, Justel)
    "analyse/bronnen/vhp/",    # API-specificatie van het VHP, gegenereerde codelijsten
    "src/main/cc/",            # prefixregister van prefix.cc
    "docs/assets/",            # huisstijl: lettertypes, logo
    "site/", ".venv/", "tools/", ".gh-pages-deploy/", "target/", ".idea/", "__pycache__/",
    ".pip-artifactory.conf",   # Jenkins: credentials van Artifactory, nooit tonen in de log
    "LICENSE",
    ".gevoelige-termen.txt",                          # lokale lijst met echte namen
    "scripts/controle_gevoelige_gegevens.py",          # dit script: bevat de patronen zelf
    "scripts/gevoelige_gegevens_uitzonderingen.txt",   # de toegestane teksten zelf
)
EIGEN_RESOURCES = ("inspectie", "/rule/", "src/main/resources/ontologies/qudt-unit-register.ttl")

# Bestanden die niet als tekst te controleren zijn: alleen met een uitzondering op het pad.
NIET_CONTROLEERBAAR = re.compile(
    r"\.(jpe?g|png|gif|heic|tiff?|bmp|webp|pdf|docx?|xlsx?|pptx?|odt|ods|msg|eml|zip|7z|mp4|mov|m4a|wav)$",
    re.I,
)
TOEGESTANE_BINAIRE = ("docs/assets/", "overrides/")

FICTIEF = re.compile(r"voorbeeld|fictie?f", re.I)

STRAAT = (
    r"straat|laan|steenweg|weg|plein|dreef|kaai|lei|baan|markt|dijk|singel|vest|hof|pad|"
    r"veld|berg|kouter|wegel|gracht|ring|park|kade|hoek"
)
RECHTSVORM = r"NV|BV|BVBA|CVBA|CV|CommV|VOF|VZW|SA|SRL|SPRL|GmbH|Ltd|BV\.|N\.V\."

PATRONEN = [
    ("kbo", re.compile(r"(?<![\w.])(?:BE\s?)?([01]\d{3})[.\s]?(\d{3})[.\s]?(\d{3})(?![\w.]|\.\d)")),
    ("rrn", re.compile(r"(?<![\w.])(\d{2})\.?(\d{2})\.?(\d{2})[-.\s]?(\d{3})\.?(\d{2})(?![\w]|\.\d)")),
    ("iban", re.compile(r"\bBE\d{2}(?:\s?\d{4}){3}\b")),
    ("email", re.compile(r"(?<![\w%:.+-])[A-Za-z0-9][A-Za-z0-9._+-]*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")),
    ("telefoon", re.compile(
        r"(?:\+32|\b0032)[\s/.-]?\d(?:[\s/.-]?\d){7,8}\b"
        r"|\b04\d{2}[\s/.]?\d{2}[\s.]?\d{2}[\s.]?\d{2}\b"
        r"|\b0\d{1,2}[\s/.]\d{3}[\s.]?\d{2}[\s.]?\d{2}\b"
    )),
    ("adres", re.compile(
        rf"\b[A-ZÀ-Ý][\wà-ÿ'-]*(?:{STRAAT})\s+\d+[a-zA-Z]?\b"
        r"|,\s*[1-9]\d{3}\s+[A-Z][a-zà-ÿ]+(?:[- ][A-Z][a-zà-ÿ]+)*"
    )),
    ("rechtsvorm", re.compile(
        rf"\b[A-Z][\w&'-]+(?:\s+[A-Z&][\w&'-]*)*\s+(?:{RECHTSVORM})(?![\w])"
        rf"|(?<![\w])(?:NV|BV|BVBA|CVBA|VZW)\s+[A-Z][\w&'-]+"
    )),
    ("aanspreking", re.compile(r"\b(?:[Dd]hr\.?|[Mm]evr\.?|[Dd]e heer|[Mm]evrouw|[Mm]eneer)\s+[A-Z][a-zà-ÿ]+")),
    ("pv-nummer", re.compile(r"\b[A-Z]{2}\.\d{2}\.[A-Z0-9]{2}\.\d{4,6}/\d{2}\b|\bOMV_\d{8,}\b")),
]


# --- controlegetallen ---------------------------------------------------------------------------

def _kbo_geldig(m: re.Match) -> bool:
    n = int("".join(m.groups()))
    s = f"{n:010d}"
    return 97 - (int(s[:8]) % 97) == int(s[8:])


def _rrn_geldig(m: re.Match) -> bool:
    jj, mm, dd, volg, cg = m.groups()
    if not (0 <= int(mm) <= 12 and 0 <= int(dd) <= 31):
        return False
    basis = int(jj + mm + dd + volg)
    return int(cg) in (97 - basis % 97, 97 - (2_000_000_000 + basis) % 97)


def _iban_geldig(tekst: str) -> bool:
    s = tekst.replace(" ", "")
    s = s[4:] + s[:4]
    cijfers = "".join(str(int(c, 36)) for c in s)
    return int(cijfers) % 97 == 1


def _echt(soort: str, m: re.Match) -> bool:
    if soort == "kbo":
        return _kbo_geldig(m)
    if soort == "rrn":
        return _rrn_geldig(m)
    if soort == "iban":
        return _iban_geldig(m.group(0))
    if soort == "email":
        return not re.search(r"@(?:[\w-]+\.)*example\.(?:org|com|net)$", m.group(0), re.I)
    return True


# --- tekst uit bestanden ------------------------------------------------------------------------

def _drawio_tekst(s: str) -> str:
    """Een drawio-bestand bewaart zijn diagrammen soms gecomprimeerd: pak ze uit."""
    delen = []
    for d in re.findall(r"<diagram[^>]*>(.*?)</diagram>", s, re.S):
        d = d.strip()
        if d and not d.startswith("<"):
            try:
                d = urllib.parse.unquote(zlib.decompress(base64.b64decode(d), -15).decode("utf-8"))
            except Exception:
                pass
        delen.append(d)
    xml = "\n".join(delen) if delen else s
    waarden = re.findall(r'\b(?:value|label|tooltip|link)="([^"]*)"', xml)
    return "\n".join(re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(w))) for w in waarden)


def _gliffy_tekst(s: str) -> str:
    teksten = re.findall(r'"(?:html|text)"\s*:\s*"((?:[^"\\]|\\.)*)"', s)
    uit = []
    for t in teksten:
        try:
            t = json.loads(f'"{t}"')
        except ValueError:
            pass
        uit.append(re.sub(r"<[^>]+>", " ", html.unescape(t)))
    return "\n".join(uit)


def _als_tekst(pad: str, inhoud: bytes) -> str | None:
    if b"\0" in inhoud[:8192]:
        return None
    try:
        s = inhoud.decode("utf-8")
    except UnicodeDecodeError:
        s = inhoud.decode("latin-1")
    if pad.endswith(".drawio"):
        return _drawio_tekst(s)
    if pad.endswith(".gliffy"):
        return _gliffy_tekst(s)
    return s


# --- selectie -----------------------------------------------------------------------------------

def _gecontroleerd(pad: str) -> bool:
    if pad.startswith(UITGESLOTEN) or pad in UITGESLOTEN:
        return False
    if pad.startswith("src/main/resources/"):
        return any(e in pad for e in EIGEN_RESOURCES)
    return True


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def _bestanden_git() -> list[str]:
    return sorted(set(_git("ls-files", "-co", "--exclude-standard").splitlines()))


def _bestanden_schijf() -> list[str]:
    uit = []
    for map_, submappen, bestanden in os.walk(ROOT):
        rel = os.path.relpath(map_, ROOT)
        rel = "" if rel == "." else rel.replace(os.sep, "/") + "/"
        submappen[:] = [d for d in submappen if _gecontroleerd(rel + d + "/") or (rel + d).startswith("src/main/resources")]
        uit += [rel + b for b in bestanden]
    return sorted(uit)


def _lees_schijf(pad: str) -> bytes | None:
    try:
        return (ROOT / pad).read_bytes()
    except OSError:
        return None


def _lees_staged(pad: str) -> bytes | None:
    r = subprocess.run(["git", "show", f":{pad}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


# --- uitzonderingen en lokale termen ------------------------------------------------------------

def _uitzonderingen() -> set[str]:
    """Regels 'tekst  # reden': de tekst (exact, hoofdlettergevoelig) of een pad mag."""
    if not UITZONDERINGEN.exists():
        return set()
    uit = set()
    for regel in UITZONDERINGEN.read_text(encoding="utf-8").splitlines():
        regel = regel.split(" #", 1)[0].strip()
        if regel and not regel.startswith("#"):
            uit.add(regel)
    return uit


def _lokale_termen() -> list[re.Pattern]:
    if not LOKALE_TERMEN.exists():
        return []
    termen = []
    for regel in LOKALE_TERMEN.read_text(encoding="utf-8").splitlines():
        regel = regel.strip()
        if regel and not regel.startswith("#"):
            termen.append(re.compile(rf"(?<!\w){re.escape(regel)}(?!\w)", re.I))
    return termen


# --- controle -----------------------------------------------------------------------------------

def controleer_tekst(pad: str, tekst: str, toegestaan: set[str], lokaal: list[re.Pattern]) -> list[str]:
    bevindingen = []
    for nr, regel in enumerate(tekst.splitlines(), 1):
        for soort, patroon in PATRONEN:
            for m in patroon.finditer(regel):
                treffer = m.group(0).strip()
                if FICTIEF.search(treffer) or treffer in toegestaan or not _echt(soort, m):
                    continue
                bevindingen.append(f"{pad}:{nr}: [{soort}] {treffer}")
        for t in lokaal:
            for m in t.finditer(regel):
                bevindingen.append(f"{pad}:{nr}: [lokaal] term uit .gevoelige-termen.txt")
    return bevindingen


def controleer(paden: list[str], lees) -> list[str]:
    toegestaan = _uitzonderingen()
    lokaal = _lokale_termen()
    bevindingen = []
    for pad in paden:
        if not _gecontroleerd(pad):
            continue
        if NIET_CONTROLEERBAAR.search(pad):
            if not pad.startswith(TOEGESTANE_BINAIRE) and pad not in toegestaan:
                bevindingen.append(f"{pad}: [bestand] niet als tekst te controleren (foto, pdf, kantoor- of mailbestand)")
            continue
        inhoud = lees(pad)
        if inhoud is None:
            continue
        tekst = _als_tekst(pad, inhoud)
        if tekst is not None:
            bevindingen += controleer_tekst(pad, tekst, toegestaan, lokaal)
    return bevindingen


UITLEG = """
Echte bedrijven, personen en dossiers horen niet in dit publieke project (CLAUDE.md, §2).
Maak de gegevens fictief: een naam met "Voorbeeld" of "Fictief", een nummer met een ongeldig
controlegetal. Is een treffer onschuldig, voeg dan de tekst met een reden toe aan
scripts/gevoelige_gegevens_uitzonderingen.txt.
"""


def _rel(pad: str) -> str | None:
    p = Path(pad).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return None


def main(argv: list[str]) -> int:
    if argv[:1] == ["--claude-hook"]:
        # PostToolUse-hook van Claude Code: exitcode 2 geeft de melding terug aan Claude.
        try:
            invoer = json.load(sys.stdin)
        except ValueError:
            return 0
        pad = _rel(invoer.get("tool_input", {}).get("file_path", "") or "")
        if not pad:
            return 0
        bevindingen = controleer([pad], _lees_schijf)
        if bevindingen:
            print("\n".join(bevindingen) + "\n" + UITLEG, file=sys.stderr)
            return 2
        return 0

    if argv[:1] == ["--bericht"]:
        tekst = Path(argv[1]).read_text(encoding="utf-8")
        tekst = "\n".join(r for r in tekst.splitlines() if not r.startswith("#"))
        tekst = re.sub(r"(?m)^Co-Authored-By:.*$", "", tekst)
        bevindingen = controleer_tekst("commitboodschap", tekst, _uitzonderingen(), _lokale_termen())
    elif argv[:1] == ["--staged"]:
        paden = _git("diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines()
        bevindingen = controleer(paden, _lees_staged)
    elif argv[:1] == ["--zonder-git"]:
        bevindingen = controleer(_bestanden_schijf(), _lees_schijf)
    elif argv:
        paden = [p for p in (_rel(a) for a in argv) if p]
        bevindingen = controleer(paden, _lees_schijf)
    else:
        bevindingen = controleer(_bestanden_git(), _lees_schijf)

    if bevindingen:
        print("\n".join(bevindingen))
        print(UITLEG)
        return 1
    print("Controle gevoelige gegevens: niets gevonden.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
