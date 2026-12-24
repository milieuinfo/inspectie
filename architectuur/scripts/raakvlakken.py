#!/usr/bin/env python3
"""Raakvlakken tussen de analyse en de architectuurbeslissingen (ADR's).

Elke ADR in architectuur/adr/ zegt in een blok `raakt` bovenaan welke use cases (UCnn), toestanden
(Tnn), voorzieningen (Vnn) en punten uit het beslisdocument (A4, B14, …) ze raakt. Dit script
gebruikt dat blok in twee richtingen, om het gesprek tussen functioneel analisten en ontwikkelteam
uit te lokken (architectuur/README.md, *Wisselwerking met de analyse*):

  FA -> team   wie een use case, het releaseplan, use-cases.md of het beslisdocument wijzigt, ziet
               welke ADR's dat raakt, met hun aannames;
  team -> FA   wie een ADR wijzigt, ziet welke use cases, toestanden, voorzieningen en punten ze raakt.

Het script waarschuwt alleen: het houdt nooit een commit tegen (exitcode 0), behalve --controle.

Gebruik:
  python3 architectuur/scripts/raakvlakken.py --staged        wat klaarstaat voor de commit (git-hook)
  python3 architectuur/scripts/raakvlakken.py --claude-hook   hook van Claude Code (JSON op stdin)
  python3 architectuur/scripts/raakvlakken.py PAD …           deze bestanden, vergeleken met HEAD
  python3 architectuur/scripts/raakvlakken.py --overzicht     per item uit de analyse: welke ADR's
  python3 architectuur/scripts/raakvlakken.py --controle      ADR's die naar iets verwijzen dat niet
                                                              (meer) bestaat; exitcode 1 als er zijn

Python >= 3.9, geen extra pakketten.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ADR_DIR = ROOT / "architectuur" / "adr"
INPUT_DIR = ROOT / "src" / "main" / "input"
USE_CASES_MD = "analyse/use-cases.md"
RELEASEPLAN = "analyse/releaseplan.yml"
BESLISDOCUMENT = "analyse/beslisdocument.md"

SOORTEN = ("use_cases", "toestanden", "voorzieningen", "beslisdocument")
NAAM = {
    "use_cases": "use case",
    "toestanden": "toestand",
    "voorzieningen": "voorziening",
    "beslisdocument": "beslisdocument",
}
PATROON = {
    "use_cases": re.compile(r"\bUC\d{2}\b"),
    "toestanden": re.compile(r"\bT\d{2}\b"),
    "voorzieningen": re.compile(r"\bV\d{2}\b"),
}
UC_DIR = re.compile(r"^src/main/input/(uc(\d{2})-[^/]+)/")
BD_KOP = re.compile(r"^#{2,4} (?:([A-E]\d{1,2})\.\s)?")
BD_RIJ = re.compile(r"^\| ([A-E]\d{1,2}) \|")


@dataclass
class Adr:
    pad: str
    titel: str
    status: str
    raakt: dict[str, set[str]] = field(default_factory=dict)
    aannames: str = ""


# --- ADR's lezen -----------------------------------------------------------------------------------

def _lijst(waarde: str) -> set[str]:
    waarde = waarde.strip()
    if waarde.startswith("[") and waarde.endswith("]"):
        waarde = waarde[1:-1]
    return {w.strip().strip("'\"") for w in waarde.split(",") if w.strip()}


def lees_adrs() -> list[Adr]:
    adrs = []
    for bestand in sorted(ADR_DIR.glob("[0-9][0-9][0-9][0-9]-*.md")):
        if bestand.name.startswith("0000-"):
            continue
        tekst = bestand.read_text(encoding="utf-8")
        raakt: dict[str, set[str]] = {s: set() for s in SOORTEN}
        if tekst.startswith("---"):
            kop = tekst.split("---", 2)[1]
            for regel in kop.splitlines():
                m = re.match(r"^\s+(\w+):\s*(.*)$", regel)
                if m and m.group(1) in SOORTEN:
                    raakt[m.group(1)] = _lijst(m.group(2))
        titel = next((r[2:].strip() for r in tekst.splitlines() if r.startswith("# ")), bestand.stem)
        status = re.search(r"\*\*Status:\*\*\s*(.+)", tekst)
        aannames = re.search(r"^## Aannames\s*\n(.*?)(?=^## |\Z)", tekst, re.S | re.M)
        adrs.append(Adr(
            pad=bestand.relative_to(ROOT).as_posix(),
            titel=titel,
            status=status.group(1).strip() if status else "?",
            raakt=raakt,
            aannames=aannames.group(1).strip() if aannames else "",
        ))
    return adrs


# --- Wat een wijziging in de analyse raakt -----------------------------------------------------------

def _git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def _gewijzigde_regels(pad: str, staged: bool) -> tuple[list[int], list[str]] | None:
    """Regelnummers (in de nieuwe versie) en tekst van gewijzigde regels; None = alles nieuw."""
    if staged:
        diff = _git("diff", "--cached", "-U0", "--", pad)
    else:
        if not _git("ls-files", "--", pad).strip():
            return None
        diff = _git("diff", "-U0", "HEAD", "--", pad)
    nummers, regels = [], []
    nieuw = 0
    for r in diff.splitlines():
        m = re.match(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", r)
        if m:
            nieuw = int(m.group(1))
            continue
        if r.startswith("+++") or r.startswith("---"):
            continue
        if r.startswith("+"):
            nummers.append(nieuw)
            regels.append(r[1:])
            nieuw += 1
        elif r.startswith("-"):
            nummers.append(nieuw)  # verwijderde regel: telt in de sectie waar ze stond
            regels.append(r[1:])
    return nummers, regels


def _inhoud(pad: str, staged: bool) -> list[str]:
    if staged:
        return _git("show", f":{pad}").splitlines()
    p = ROOT / pad
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else []


def _secties_beslisdocument(inhoud: list[str]) -> list[str | None]:
    """Per regel (1-gebaseerd, index 0 ongebruikt) het punt van het beslisdocument waarin ze staat."""
    punt: str | None = None
    per_regel: list[str | None] = [None]
    for regel in inhoud:
        kop = BD_KOP.match(regel)
        if kop:
            punt = kop.group(1)  # kop zonder punt (bv. "## 6. Deel E") sluit het vorige punt af
        rij = BD_RIJ.match(regel)
        per_regel.append(rij.group(1) if rij else punt)
    return per_regel


def geraakt_door_analyse(paden: list[str], staged: bool) -> dict[str, set[str]]:
    geraakt: dict[str, set[str]] = {s: set() for s in SOORTEN}
    for pad in paden:
        uc = UC_DIR.match(pad)
        relevant = uc or pad in (USE_CASES_MD, RELEASEPLAN, BESLISDOCUMENT)
        if not relevant:
            continue
        diff = _gewijzigde_regels(pad, staged)
        inhoud = _inhoud(pad, staged)
        nummers, regels = diff if diff is not None else (list(range(1, len(inhoud) + 1)), inhoud)
        if not regels and not (uc and diff is None):
            continue
        if uc:
            geraakt["use_cases"].add(f"UC{uc.group(2)}")
        if pad == BESLISDOCUMENT:
            secties = _secties_beslisdocument(inhoud)
            for n in nummers:
                if 0 < n < len(secties) and secties[n]:
                    geraakt["beslisdocument"].add(secties[n])
        else:
            for regel in regels:
                for soort, patroon in PATROON.items():
                    geraakt[soort].update(patroon.findall(regel))
    return geraakt


# --- Bestaande items in de analyse ----------------------------------------------------------------

def bestaande_items() -> dict[str, set[str]]:
    def lees(pad: str) -> str:
        p = ROOT / pad
        return p.read_text(encoding="utf-8") if p.exists() else ""

    ucs = {f"UC{m.group(2)}" for d in INPUT_DIR.glob("uc*") if (m := UC_DIR.match(f"src/main/input/{d.name}/"))}
    toestanden = set(re.findall(r"^\| \*\*(T\d{2}) ", lees(USE_CASES_MD), re.M))
    voorzieningen = set(re.findall(r"\bid: (V\d{2})\b", lees(RELEASEPLAN)))
    bd = lees(BESLISDOCUMENT)
    punten = set(re.findall(r"^#{2,4} ([A-E]\d{1,2})\.\s", bd, re.M)) \
        | set(re.findall(r"^\| ([A-E]\d{1,2}) \|", bd, re.M))
    return {"use_cases": ucs, "toestanden": toestanden, "voorzieningen": voorzieningen, "beslisdocument": punten}


def _uc_titel(uc: str) -> str:
    for d in INPUT_DIR.glob(f"uc{uc[2:]}-*"):
        return d.name
    return uc


# --- Meldingen --------------------------------------------------------------------------------------

def melding_analyse_naar_team(geraakt: dict[str, set[str]], adrs: list[Adr]) -> str:
    blokken = []
    for adr in adrs:
        raak = {s: sorted(adr.raakt[s] & geraakt[s]) for s in SOORTEN}
        if not any(raak.values()):
            continue
        items = ", ".join(i for s in SOORTEN for i in raak[s])
        blok = f"- {adr.pad} ({adr.titel}; {adr.status}) via {items}"
        if adr.aannames:
            aannames = " ".join(adr.aannames.split())
            blok += f"\n  Aannames: {aannames[:400]}{'…' if len(aannames) > 400 else ''}"
        blokken.append(blok)
    if not blokken:
        return ""
    return (
        "RAAKVLAK MET DE ARCHITECTUUR: deze wijziging aan de analyse raakt architectuurbeslissingen.\n"
        + "\n".join(blokken)
        + "\nBespreek de wijziging met het ontwikkelteam: vermeld de ADR('s) in de beschrijving van de PR"
        " en vraag iemand van het team om mee te lezen. Klopt een aanname niet meer, dan krijgt de ADR de"
        " status 'te herzien' (architectuur/README.md, Wisselwerking met de analyse)."
    )


def melding_team_naar_analyse(adr_paden: list[str], adrs: list[Adr]) -> str:
    blokken = []
    for adr in adrs:
        if adr.pad not in adr_paden:
            continue
        delen = [f"{NAAM[s]}: {', '.join(sorted(adr.raakt[s]))}" for s in SOORTEN if adr.raakt[s]]
        if not delen:
            blokken.append(f"- {adr.pad} ({adr.titel}): het blok 'raakt' is leeg. Vul het in.")
            continue
        ucs = [f"    {_uc_titel(u)}" for u in sorted(adr.raakt["use_cases"])]
        blokken.append(f"- {adr.pad} ({adr.titel}) raakt " + "; ".join(delen) + ("\n" + "\n".join(ucs) if ucs else ""))
    if not blokken:
        return ""
    return (
        "RAAKVLAK MET DE ANALYSE: deze architectuurbeslissing raakt de use cases van de functioneel analisten.\n"
        + "\n".join(blokken)
        + "\nLaat een functioneel analist meelezen: vermeld de geraakte use cases in de beschrijving van de PR."
        " Maakt de beslissing een use case onmogelijk of anders, dan wordt dat een vraag aan de FA's in"
        " analyse/beslisdocument.md, geen stille afwijking."
    )


def meldingen(paden: list[str], staged: bool) -> str:
    adrs = lees_adrs()
    if not adrs:
        return ""
    adr_paden = [p for p in paden if p.startswith("architectuur/adr/") and not p.endswith("0000-sjabloon.md")]
    delen = [
        melding_analyse_naar_team(geraakt_door_analyse(paden, staged), adrs),
        melding_team_naar_analyse(adr_paden, adrs),
    ]
    return "\n\n".join(d for d in delen if d)


def overzicht() -> int:
    adrs = lees_adrs()
    index: dict[str, list[str]] = {}
    for adr in adrs:
        for s in SOORTEN:
            for item in adr.raakt[s]:
                index.setdefault(item, []).append(Path(adr.pad).stem)
    if not index:
        print("Geen ADR's met een blok 'raakt'.")
        return 0
    for item in sorted(index, key=lambda i: (i[0] != "U", i)):
        print(f"{item:6} {', '.join(sorted(index[item]))}")
    return 0


def controle() -> int:
    bestaand = bestaande_items()
    fouten = []
    for adr in lees_adrs():
        for s in SOORTEN:
            for item in sorted(adr.raakt[s] - bestaand[s]):
                fouten.append(f"{adr.pad}: {NAAM[s]} {item} bestaat niet (meer) in de analyse")
    if fouten:
        print("\n".join(fouten))
        print("Hernummerd, gesplitst of geschrapt? Pas het blok 'raakt' aan en bespreek het met de FA's.")
        return 1
    print("Raakvlakken: alle verwijzingen in de ADR's bestaan.")
    return 0


def _rel(pad: str) -> str | None:
    try:
        return Path(pad).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return None


def main(argv: list[str]) -> int:
    if argv[:1] == ["--claude-hook"]:
        try:
            invoer = json.load(sys.stdin)
        except ValueError:
            return 0
        pad = _rel(invoer.get("tool_input", {}).get("file_path", "") or "")
        tekst = meldingen([pad], staged=False) if pad else ""
        if tekst:
            print(json.dumps({
                "systemMessage": tekst,
                "hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": tekst},
            }, ensure_ascii=False))
        return 0
    if argv[:1] == ["--overzicht"]:
        return overzicht()
    if argv[:1] == ["--controle"]:
        return controle()
    if argv[:1] == ["--staged"]:
        paden = _git("diff", "--cached", "--name-only", "--diff-filter=ACMRD").splitlines()
        tekst = meldingen(paden, staged=True)
    else:
        tekst = meldingen([p for p in (_rel(a) for a in argv) if p], staged=False)
    if tekst:
        print(tekst, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
