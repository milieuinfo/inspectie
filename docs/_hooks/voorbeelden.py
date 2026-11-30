"""MkDocs-hook: publiceert de datavoorbeelden uit src/main/input/ zonder ze te kopiëren.

Elke directory `src/main/input/<casus>/` met een README.md wordt één pagina
`datavoorbeelden/<casus>.md`, achteraan in de sectie Datavoorbeelden van de navigatie:

1. de README (intent, bron, transformatie);
2. elk Mermaid-diagram (`*.mmd`), als diagram getekend;
3. de bespreking (`bespreking.md`), met de koppen één niveau lager;
4. de Turtle-bestanden (`*.ttl`), ingeklapt; een groot bestand enkel als link.

Relatieve links in README en bespreking wijzen naar bestanden in de repo; ze worden links naar
GitHub. De overzichtspagina `datavoorbeelden/index.md` krijgt onderaan een tabel met alle
voorbeelden. Een nieuw voorbeeld verschijnt zo op de site zodra het gecommit is.
"""

import logging
import re
import sys
from pathlib import Path

from mkdocs.structure.files import File

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo import REPO_URL, ROOT, absolute_links  # noqa: E402

log = logging.getLogger("mkdocs.hooks.voorbeelden")

INPUT = ROOT / "src" / "main" / "input"
SECTION = "Datavoorbeelden"
MAX_TTL_BYTES = 150_000


def _examples():
    if not INPUT.is_dir():
        return []
    return sorted(d for d in INPUT.iterdir() if d.is_dir() and (d / "README.md").is_file())


def _title(readme, fallback):
    match = re.search(r"(?m)^# (.+)$", readme)
    return match.group(1).strip() if match else fallback


def _summary(readme):
    """De eerste alinea na de titel, voor de overzichtstabel."""
    body = re.sub(r"(?m)^# .+$", "", readme, count=1).strip()
    for para in re.split(r"\n\s*\n", body):
        para = " ".join(para.split())
        if para and not para.startswith(("#", "|", "```", "<", "-", "*", ">")):
            return para.replace("|", "\\|")
    return ""


def _absolute_links(text, folder):
    return absolute_links(text, folder)


def _demote(text):
    """Elke kop één niveau lager, buiten codeblokken."""
    out, fence = [], None
    for line in text.splitlines():
        stripped = line.lstrip()
        marker = re.match(r"(`{3,}|~{3,})", stripped)
        if marker:
            if fence is None:
                fence = marker.group(1)
            elif stripped.startswith(fence):
                fence = None
        if fence is None and re.match(r"#{1,5} ", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def _fence(content, lang):
    ticks = "`" * max(3, max((len(m) for m in re.findall(r"`+", content)), default=0) + 1)
    return f"{ticks}{lang}\n{content.rstrip()}\n{ticks}\n"


def _page(folder):
    readme = (folder / "README.md").read_text(encoding="utf-8")
    repo_dir = f"{REPO_URL}/tree/main/{folder.relative_to(ROOT).as_posix()}"
    parts = [_absolute_links(readme.rstrip(), folder) + "\n"]
    parts.append(f'!!! hulpmiddel "Bronbestanden"\n    Alle bestanden van dit voorbeeld staan in '
                 f"[`{folder.relative_to(ROOT).as_posix()}/`]({repo_dir}).\n")

    diagrams = sorted(folder.glob("*.mmd"))
    if diagrams:
        parts.append("## Diagram\n")
        for mmd in diagrams:
            if len(diagrams) > 1:
                parts.append(f"### `{mmd.name}`\n")
            parts.append(_fence(mmd.read_text(encoding="utf-8"), "mermaid"))

    discussion = folder / "bespreking.md"
    if discussion.is_file():
        text = discussion.read_text(encoding="utf-8")
        text = re.sub(r"(?m)\A# .+\n", "", text)  # eigen titel vervalt: de sectie heet Bespreking
        parts.append("## Bespreking\n")
        parts.append(_absolute_links(_demote(text.strip()), folder) + "\n")

    turtle = sorted(folder.glob("*.ttl"))
    if turtle:
        parts.append("## Turtle\n")
        for ttl in turtle:
            url = f"{REPO_URL}/blob/main/{ttl.relative_to(ROOT).as_posix()}"
            if ttl.stat().st_size > MAX_TTL_BYTES:
                parts.append(f"- [`{ttl.name}`]({url}) (te groot om hier te tonen)\n")
                continue
            body = _fence(ttl.read_text(encoding="utf-8"), "turtle")
            indented = "\n".join(("    " + l) if l else "" for l in body.splitlines())
            parts.append(f'??? note "`{ttl.name}`"\n\n    [Op GitHub]({url})\n\n{indented}\n')
    return "\n".join(parts)


def on_config(config):
    nav = config.get("nav") or []
    for entry in nav:
        if isinstance(entry, dict) and SECTION in entry:
            items = entry[SECTION]
            for folder in _examples():
                title = _title((folder / "README.md").read_text(encoding="utf-8"), folder.name)
                items.append({title: f"datavoorbeelden/{folder.name}.md"})
            break
    else:
        log.error("Sectie '%s' ontbreekt in de nav van mkdocs.yml", SECTION)
    return config


def on_files(files, config):
    for folder in _examples():
        files.append(File.generated(config, f"datavoorbeelden/{folder.name}.md",
                                    content=_page(folder)))
    return files


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "datavoorbeelden/index.md":
        return markdown
    examples = _examples()
    if not examples:
        return markdown + "\n!!! info \"Nog geen datavoorbeelden\"\n    De eerste casussen zijn in voorbereiding.\n"
    rows = ["| Voorbeeld | Waarover |", "|---|---|"]
    for folder in examples:
        readme = (folder / "README.md").read_text(encoding="utf-8")
        rows.append(f"| [{_title(readme, folder.name)}]({folder.name}.md) | {_summary(_absolute_links(readme, folder))} |")
    return markdown + "\n" + "\n".join(rows) + "\n"
