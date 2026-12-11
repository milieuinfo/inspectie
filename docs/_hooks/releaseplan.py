"""MkDocs-hook: het releaseplan (`analyse/releaseplan.yml`) als pagina Analyse > Releaseplan, met controles.

Niets wordt naar `docs/` gekopieerd. Bronnen:

- `analyse/releaseplan.yml`: per release de use cases, voor wie (`uitrol`), eventueel een deel ervan;
- elke `src/main/input/ucNN-…/usecase.md`: bovenaan een blok met `begin` en `eind` (toestanden) en
  `start: true` als de use case zonder voorafgaande toestand kan beginnen;
- `analyse/use-cases.md`: de tabel *Toestanden* (betekenis, rustpunt) en de tabel *Use cases* (de
  groepen, die de kolommen van de kaart zijn).

De hook maakt de pagina `analyse/releaseplan.md` en vult twee werkdocumenten aan op de site: in
`use-cases.md` de kolommen *Bereikt door* en *Begin van* (toestanden) en *Begin → eind* en *Release*
(use cases); in `validatie-use-cases.md` een kolom *Release* en de volgorde van validatie (op de plaats
van `<!-- releaseplan: volgorde -->`).

Controles (een fout breekt `mkdocs build --strict`):
- de use cases in `src/main/input/` en in de tabel van `use-cases.md` zijn dezelfde;
- elke toestand in een use case staat in de tabel *Toestanden*;
- elke use case staat in het releaseplan, en elke use case in het plan bestaat;
- `begin`/`eind` in het plan zijn toestanden van die use case;
- **elke release is bruikbaar**, per groep (`pilot`, `iedereen`): elke toestand die het werk in die
  release kan bereiken, leidt in die release naar een rustpunt (of een `overgang` van die release).

Dezelfde controles los, zonder de site te bouwen:

    .venv/bin/python docs/_hooks/releaseplan.py
"""

import html
import logging
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo import ROOT, github_url  # noqa: E402

log = logging.getLogger("mkdocs.hooks.releaseplan")

SOURCE = ROOT / "analyse" / "releaseplan.yml"
USE_CASES_MD = ROOT / "analyse" / "use-cases.md"
INPUT = ROOT / "src" / "main" / "input"
PAGE = "analyse/releaseplan.md"
GROEPEN = ("pilot", "iedereen")
LATER = "Later"
ENTRY_KEYS = {"uc", "uitrol", "begin", "eind", "deel", "zonder"}
MARKER = "<!-- releaseplan: volgorde -->"


def _uc_key(uc):
    return int(uc[2:])


def _sorted(items):
    return sorted(items, key=lambda x: int(re.sub(r"\D", "", x) or 0))


# --------------------------------------------------------------------------- inlezen

def use_cases():
    """{'UC05': {path, titel, begin, eind, start, toestanden}} uit src/main/input/ucNN-…/usecase.md."""
    found = {}
    for path in sorted(INPUT.glob("uc*/usecase.md")):
        match = re.match(r"uc(\d+)-", path.parent.name)
        if not match:
            continue
        text = path.read_text(encoding="utf-8")
        meta = {}
        fm = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if fm:
            meta = yaml.safe_load(fm.group(1)) or {}
        head = re.search(r"(?m)^# (.+)$", text)
        title = re.sub(r"^UC\d+\s*[—–-]\s*", "", head.group(1)).strip() if head else path.parent.name
        found[f"UC{int(match.group(1)):02d}"] = {
            "path": path, "titel": title,
            "begin": set(meta.get("begin") or []), "eind": set(meta.get("eind") or []),
            "start": bool(meta.get("start")), "toestanden": bool(fm),
        }
    return found


def _section(text, title):
    part = text.split(f"\n## {title}\n", 1)
    return part[1].split("\n## ", 1)[0] if len(part) == 2 else ""


def toestanden():
    """{'T12': (naam, rustpunt)} uit de tabel Toestanden in use-cases.md."""
    found = {}
    for line in _section(USE_CASES_MD.read_text(encoding="utf-8"), "Toestanden").splitlines():
        m = re.match(r"\|\s*\*\*(T\d+) ([^*]+)\*\*\s*\|[^|]*\|\s*([^|]*)\|", line)
        if m:
            found[m.group(1)] = (m.group(2).strip(), m.group(3).strip().lower() == "ja")
    return found


def kolommen():
    """[(groep, [UC…])] uit de tabel Use cases in use-cases.md, in volgorde."""
    groups = []
    for line in _section(USE_CASES_MD.read_text(encoding="utf-8"), "Use cases").splitlines():
        g = re.match(r"\|\s*\|\s*\*\*([^*]+)\*\*", line)
        u = re.match(r"\|\s*\[(UC\d+)\]", line)
        if g:
            groups.append((g.group(1).strip(), []))
        elif u and groups:
            groups[-1][1].append(u.group(1))
    return groups


def load():
    return yaml.safe_load(SOURCE.read_text(encoding="utf-8"))


def _groepen(entry):
    return GROEPEN if entry.get("uitrol") == "iedereen" else ("pilot",)


# --------------------------------------------------------------------------- controles

def beschikbaar(plan, ucs, index, groep):
    """{uc: (begin, eind)} wat de groep na release `index` in DBS kan."""
    avail = {}
    for release in plan["releases"][: index + 1]:
        if release.get("release") == LATER:
            continue
        for entry in release.get("use_cases") or []:
            uc = entry.get("uc")
            if uc not in ucs or groep not in _groepen(entry):
                continue
            full_b, full_e = ucs[uc]["begin"], ucs[uc]["eind"]
            b = set(entry["begin"]) if "begin" in entry else full_b
            e = set(entry["eind"]) if "eind" in entry else full_e
            old_b, old_e = avail.get(uc, (set(), set()))
            avail[uc] = (old_b | b, old_e | e)
    return avail


def _eerste_release(plan, uc, groep):
    for release in plan["releases"]:
        for entry in release.get("use_cases") or []:
            if entry.get("uc") == uc and groep in _groepen(entry):
                return release.get("release")
    return None


def bruikbaarheid(plan, ucs, states):
    """Fouten: per release en groep de toestanden die geen rustpunt kunnen bereiken."""
    errors = []
    rust = {t for t, (_, r) in states.items() if r}
    for index, release in enumerate(plan["releases"]):
        name = release.get("release")
        if name == LATER:
            continue
        for groep in GROEPEN:
            avail = beschikbaar(plan, ucs, index, groep)
            ends = rust | {o["toestand"] for o in release.get("overgang") or []
                           if o.get("groep", groep) == groep}
            reached = set()
            for uc, (b, e) in avail.items():
                if ucs[uc]["start"]:
                    reached |= e
            todo = list(reached)
            while todo:
                state = todo.pop()
                for uc, (b, e) in avail.items():
                    if state in b:
                        for nxt in e - reached:
                            reached.add(nxt)
                            todo.append(nxt)
            good = set(ends)
            changed = True
            while changed:
                changed = False
                for state in reached - good:
                    if any(state in b and e & good for b, e in avail.values()):
                        good.add(state)
                        changed = True
            for state in _sorted(reached - good):
                later = sorted({f"{uc} ({_eerste_release(plan, uc, groep) or 'nog niet ingepland'})"
                                for uc, info in ucs.items()
                                if state in info["begin"] and uc not in avail}, key=lambda s: s)
                hint = f"; verder kan het met {', '.join(later)}" if later else ""
                errors.append(f"{name} ({groep}): werk in {state} ({states.get(state, ('?',))[0]}) "
                              f"kan in deze release geen rustpunt bereiken{hint}")
    return errors


def check(plan, ucs, states):
    errors = []
    table = {uc for _, items in kolommen() for uc in items}
    for uc in _sorted(set(ucs) - table):
        errors.append(f"{uc} staat niet in de tabel Use cases van analyse/use-cases.md")
    for uc in _sorted(table - set(ucs)):
        errors.append(f"{uc} staat in analyse/use-cases.md, maar er is geen src/main/input/{uc.lower()}-…/usecase.md")
    for uc, info in ucs.items():
        for state in _sorted((info["begin"] | info["eind"]) - set(states)):
            errors.append(f"{uc}: toestand {state} staat niet in de tabel Toestanden")
    planned = set()
    names = set()
    for release in plan.get("releases") or []:
        name = release.get("release")
        if name in names:
            errors.append(f"release {name} staat twee keer in het plan")
        names.add(name)
        for entry in release.get("use_cases") or []:
            uc = entry.get("uc")
            where = f"{name} / {uc}"
            if uc not in ucs:
                errors.append(f"{where}: use case bestaat niet in src/main/input/")
                continue
            planned.add(uc)
            if entry.get("uitrol") not in GROEPEN:
                errors.append(f"{where}: uitrol moet {' of '.join(GROEPEN)} zijn")
            if set(entry) - ENTRY_KEYS:
                errors.append(f"{where}: onbekende sleutel(s) {', '.join(sorted(set(entry) - ENTRY_KEYS))}")
            for key in ("begin", "eind"):
                extra = set(entry.get(key) or []) - ucs[uc][key]
                if extra:
                    errors.append(f"{where}: {key} {', '.join(_sorted(extra))} is geen {key}toestand van {uc}")
        for o in release.get("overgang") or []:
            if o.get("toestand") not in states:
                errors.append(f"{name}: overgang naar onbekende toestand {o.get('toestand')}")
            if o.get("groep", "pilot") not in GROEPEN:
                errors.append(f"{name}: overgang met onbekende groep {o.get('groep')}")
    for uc in _sorted(set(ucs) - planned):
        errors.append(f"{uc} ({ucs[uc]['titel']}) staat in geen enkele release (ook niet onder {LATER})")
    errors += check_voorzieningen(plan, ucs)
    if not errors:
        errors += bruikbaarheid(plan, ucs, states)
    return errors


SOORTEN = ("technisch", "operationeel")


def _eerste_index(plan, key, value):
    """Index van de eerste release (Later niet meegerekend) met die use case of voorziening."""
    for index, release in enumerate(plan["releases"]):
        if release.get("release") == LATER:
            continue
        if any(e.get(key) == value for e in release.get("use_cases" if key == "uc" else "voorzieningen") or []):
            return index
    return None


def _eerste_index_zonder(plan, uc, vid):
    """Eerste release (Later niet meegerekend) met de use case, behalve waar ze uitdrukkelijk `zonder` vid komt."""
    for index, release in enumerate(plan["releases"]):
        if release.get("release") == LATER:
            continue
        if any(e.get("uc") == uc and vid not in (e.get("zonder") or []) for e in release.get("use_cases") or []):
            return index
    return None


def check_voorzieningen(plan, ucs):
    errors = []
    defs = plan.get("voorzieningen") or []
    ids = [v.get("id") for v in defs]
    for vid in {i for i in ids if ids.count(i) > 1}:
        errors.append(f"voorziening {vid} is twee keer gedefinieerd")
    used = set()
    for release in plan.get("releases") or []:
        for e in release.get("voorzieningen") or []:
            if not isinstance(e, dict) or e.get("v") not in ids:
                errors.append(f"{release.get('release')}: onbekende voorziening {e}")
            else:
                used.add(e["v"])
                if set(e) - {"v", "deel"}:
                    errors.append(f"{release.get('release')} / {e['v']}: onbekende sleutel(s) {', '.join(sorted(set(e) - {'v', 'deel'}))}")
    for release in plan.get("releases") or []:
        for e in release.get("use_cases") or []:
            for vid in e.get("zonder") or []:
                if vid not in ids:
                    errors.append(f"{release.get('release')} / {e.get('uc')}: zonder onbekende voorziening {vid}")
    for v in defs:
        vid = v.get("id")
        if v.get("soort") not in SOORTEN:
            errors.append(f"{vid}: soort moet {' of '.join(SOORTEN)} zijn")
        if vid not in used:
            errors.append(f"{vid} ({v.get('naam')}) staat in geen enkele release (ook niet onder {LATER})")
        v_index = _eerste_index(plan, "v", vid)
        for uc in v.get("nodig_voor") or []:
            if uc not in ucs:
                errors.append(f"{vid}: nodig_voor verwijst naar onbekende use case {uc}")
                continue
            uc_index = _eerste_index_zonder(plan, uc, vid)
            if uc_index is not None and (v_index is None or v_index > uc_index):
                waar = plan["releases"][v_index]["release"] if v_index is not None else LATER
                errors.append(f"{uc} komt in {plan['releases'][uc_index]['release']}, maar steunt op {vid} "
                              f"({v.get('naam')}), die pas in {waar} komt")
    return errors


def voorzieningen_index(plan):
    return {v["id"]: v for v in plan.get("voorzieningen") or [] if "id" in v}


def _v_card(entry, defs):
    v = defs.get(entry.get("v"), {})
    parts = [f'<span class="rp-uc">{html.escape(entry.get("v", ""))}</span>',
             f'<span class="rp-uitrol">{html.escape(v.get("soort", ""))}</span>',
             f'<span class="rp-titel">{html.escape(v.get("naam", ""))}</span>']
    if entry.get("deel"):
        parts.append(f'<span class="rp-deel">{html.escape(entry["deel"])}</span>')
    return f'<div class="rp-kaart rp-v rp-{html.escape(v.get("soort", ""))}" title="{html.escape(v.get("bron", ""))}">' + "".join(parts) + "</div>"


def releases_van_v(plan, vid):
    out = []
    for release in plan["releases"]:
        for e in release.get("voorzieningen") or []:
            if e.get("v") == vid:
                out.append(release["release"] + (f" ({e['deel']})" if e.get("deel") else ""))
    return ", ".join(out)


# --------------------------------------------------------------------------- weergave

def _uc_link(uc, ucs, label=None):
    if uc not in ucs:
        return html.escape(uc)
    return (f'<a href="{github_url(ucs[uc]["path"])}" title="{html.escape(ucs[uc]["titel"])}">'
            f"{html.escape(label or uc)}</a>")


def _card(entry, ucs):
    uc, uitrol = entry["uc"], entry.get("uitrol", "pilot")
    parts = [f'<span class="rp-uc">{_uc_link(uc, ucs)}</span>',
             f'<span class="rp-uitrol">{html.escape(uitrol)}</span>',
             f'<span class="rp-titel">{html.escape(ucs.get(uc, {}).get("titel", ""))}</span>']
    if entry.get("deel"):
        parts.append(f'<span class="rp-deel">{html.escape(entry["deel"])}</span>')
    css = "rp-kaart rp-" + uitrol + (" rp-gedeeltelijk" if ("begin" in entry or "eind" in entry) else "")
    return f'<div class="{css}">' + "".join(parts) + "</div>"


def releases_van(plan, uc):
    """'R1 (pilot, deel), R2 (pilot), R6' voor een use case."""
    out = []
    for release in plan["releases"]:
        for entry in release.get("use_cases") or []:
            if entry.get("uc") == uc:
                notes = [] if entry.get("uitrol") == "iedereen" else ["pilot"]
                if "begin" in entry or "eind" in entry:
                    notes.append("deel")
                out.append(release["release"] + (f" ({', '.join(notes)})" if notes else ""))
    return ", ".join(out)


def render(plan, ucs, states):
    cols = kolommen()
    rust = [f"{t} {n}" for t, (n, r) in states.items() if r]
    out = [
        "---", "hide:", "  - navigation", "  - toc", "---", "",  # de kaart is breed
        "# Releaseplan (voorstel)", "",
        '!!! warning "Voorstel van de analyse"',
        "    Een eerste voorstel (11/12/2026) om met de business af te stemmen, geen beslissing: zie "
        "[beslisdocument, A16](beslisdocument.md#a16-releaseplan-bevestigen). Vertrekpunt was de "
        f"[Gliffy-storymap]({github_url(ROOT / 'analyse/bronnen/storymap', 'tree')}).", "",
        "Wat wordt wanneer opgeleverd, en voor wie. De **kolommen** zijn de groepen van "
        "[use cases](use-cases.md), de **rijen** de releases in volgorde: de volgorde is de prioriteit, "
        "en ze bepaalt ook welke use cases eerst gevalideerd worden "
        "([validatie](validatie-use-cases.md)). Elk kaartje is een use case; een gestreepte rand "
        "betekent dat de release maar een deel ervan brengt.", "",
        f"**Voor wie.** *pilot*: {html.escape(str(plan.get('pilot', '')))}. *iedereen*: alle "
        f"toezichthouders. {html.escape(str(plan.get('voor_wie', '')))}", "",
        f"**Elke release is bruikbaar.** Wat in een release begint, kan in die release tot een rustpunt: "
        f"{', '.join(rust)}. De build controleert dat per groep met de begin- en eindtoestanden van de "
        f"use cases. Bron: [`analyse/releaseplan.yml`]({github_url(SOURCE)}).", "",
        "## Kaart", "",
        '<div class="rp-legende"><span class="rp-kaart rp-pilot">pilot</span>'
        '<span class="rp-kaart rp-iedereen">iedereen</span>'
        '<span class="rp-kaart rp-gedeeltelijk">deel van de use case</span>'
        '<span class="rp-kaart rp-v rp-technisch">voorziening, technisch</span>'
        '<span class="rp-kaart rp-v rp-operationeel">voorziening, operationeel</span></div>', "",
        '<div class="rp-scroll"><table class="rp-tabel"><thead><tr><th>Release</th><th>Voorzieningen</th>'
        + "".join(f"<th>{html.escape(g)}</th>" for g, _ in cols) + "</tr></thead><tbody>",
    ]
    col_of = {uc: i for i, (_, items) in enumerate(cols) for uc in items}
    defs = voorzieningen_index(plan)
    for release in plan["releases"]:
        head = (f'<th><span class="rp-release">{html.escape(release["release"])}</span> '
                f'{html.escape(release.get("naam") or "")}')
        if release.get("toelichting"):
            head += f'<br><small>{html.escape(release["toelichting"])}</small>'
        for o in release.get("overgang") or []:
            head += (f'<br><small class="rp-overgang">Overgang ({html.escape(o.get("groep", "pilot"))}): '
                     f'{html.escape(o["toestand"])}, {html.escape(o.get("reden", ""))}</small>')
        cells = [[] for _ in cols]
        for entry in release.get("use_cases") or []:
            if entry.get("uc") in col_of:
                cells[col_of[entry["uc"]]].append(_card(entry, ucs))
        vcell = "".join(_v_card(e, defs) for e in release.get("voorzieningen") or [])
        out.append(f"<tr>{head}</th><td>{vcell}</td>" + "".join(f"<td>{''.join(c)}</td>" for c in cells) + "</tr>")
    out.append("</tbody></table></div>")
    out += ["", "## Voorzieningen", "",
            "Wat opgeleverd wordt zonder use case te zijn: *technisch* (in de applicatie) of *operationeel* "
            "(errond). Een voorziening komt ten laatste in de release waarin een use case er een eerste keer "
            "om vraagt; de build controleert dat. Mobiel gebruik is nooit verplicht: registratie achteraf op "
            "een pc kan altijd.", "",
            "| Voorziening | Soort | Release | Nodig voor | Herkomst |", "|---|---|---|---|---|"]
    for vid, v in defs.items():
        nodig = ", ".join(_uc_link(u, ucs) for u in v.get("nodig_voor") or []) or "—"
        out.append(f"| **{vid}** {html.escape(v.get('naam', ''))} | {v.get('soort', '')} | "
                   f"{releases_van_v(plan, vid) or '—'} | {nodig} | {html.escape(v.get('bron', ''))} |")
    out += ["", "## Per use case", "", "| Use case | Release |", "|---|---|"]
    for _, items in cols:
        for uc in items:
            if uc in ucs:
                out.append(f"| {_uc_link(uc, ucs)} {html.escape(ucs[uc]['titel'])} | {releases_van(plan, uc)} |")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- werkdocumenten aanvullen

def _extend_tables(markdown, extend):
    """Voegt kolommen toe aan Markdown-tabellen: `extend(header, row)` geeft de extra cellen of None."""
    out, header = [], None
    for line in markdown.splitlines():
        if not line.startswith("|"):
            header = None
            out.append(line)
            continue
        if header is None:
            header = line
            extra = extend(header, None)
        elif re.match(r"\|[-| :]+\|$", line):
            extra = extend(header, "---") if extend(header, None) else None
            if extra is not None:
                extra = ["---"] * len(extra)
        else:
            extra = extend(header, line)
        out.append(line + "".join(f" {c} |" for c in extra) if extra is not None else line)
    return "\n".join(out)


def _states_text(states_):
    return ", ".join(_sorted(states_))


def verrijk_use_cases(markdown, plan, ucs, states):
    def extend(header, row):
        if header.startswith("| Toestand |"):
            if row is None:
                return ["Bereikt door", "Begin van"]
            m = re.match(r"\|\s*\*\*(T\d+)", row)
            if not m:
                return ["", ""]
            t = m.group(1)
            by = ", ".join(_sorted(u for u, i in ucs.items() if t in i["eind"])) or "—"
            of = _sorted(u for u, i in ucs.items() if t in i["begin"])
            if states.get(t, ("", False))[1]:
                of.append("einde")
            return [by, ", ".join(of) or "—"]
        if header.startswith("| # | Use case |"):
            if row is None:
                return ["Begin → eind", "Release"]
            m = re.match(r"\|\s*\[(UC\d+)\]", row)
            if not m or m.group(1) not in ucs:
                return ["", ""]
            info = ucs[m.group(1)]
            span = ""
            if info["toestanden"]:
                begin = _states_text(info["begin"])
                if info["start"]:
                    begin = f"{begin} of start" if begin else "start"
                span = f"{begin or '—'} → {_states_text(info['eind']) or '—'}"
            return [span, releases_van(plan, m.group(1))]
        return None
    return _extend_tables(markdown, extend)


def volgorde(plan, ucs):
    rows = ["| Release | Eerst te valideren | Voor wie |", "|---|---|---|"]
    seen = set()
    for release in plan["releases"]:
        new = [e for e in release.get("use_cases") or [] if e.get("uc") not in seen]
        seen |= {e.get("uc") for e in new}
        if not new:
            continue
        groepen = sorted({e.get("uitrol") for e in new})
        rows.append(f"| [{release['release']} {release.get('naam', '')}](releaseplan.md) | "
                    + ", ".join(f"{e['uc']} {ucs[e['uc']]['titel']}" for e in new if e.get("uc") in ucs)
                    + f" | {', '.join(groepen)} |")
    return "\n".join(rows)


def verrijk_validatie(markdown, plan, ucs):
    def extend(header, row):
        if not header.startswith("| Use case | Wat de gebruiker doet |"):
            return None
        if row is None:
            return ["Release"]
        m = re.match(r"\|\s*(UC\d+)", row)
        return [releases_van(plan, m.group(1)) if m else ""]
    return _extend_tables(markdown.replace(MARKER, volgorde(plan, ucs)), extend)


# --------------------------------------------------------------------------- MkDocs

def on_files(files, config):
    from mkdocs.structure.files import File

    plan, ucs, states = load(), use_cases(), toestanden()
    for error in check(plan, ucs, states):
        log.error("Releaseplan: %s", error)
    files.append(File.generated(config, PAGE, content=render(plan, ucs, states)))
    return files


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "analyse/use-cases.md":
        return verrijk_use_cases(markdown, load(), use_cases(), toestanden())
    if page.file.src_uri == "analyse/validatie-use-cases.md":
        return verrijk_validatie(markdown, load(), use_cases())
    return markdown


if __name__ == "__main__":
    plan, ucs, states = load(), use_cases(), toestanden()
    errors = check(plan, ucs, states)
    for error in errors:
        print(f"fout: {error}")
    print(f"{len(plan['releases'])} releases, {len(ucs)} use cases, {len(plan.get('voorzieningen') or [])} voorzieningen, {len(states)} toestanden, "
          f"{len(errors)} fout(en)")
    sys.exit(1 if errors else 0)
