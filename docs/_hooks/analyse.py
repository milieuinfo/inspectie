"""MkDocs-hook: publiceert werkdocumenten van de analyse uit `analyse/` zonder ze te kopiëren.

Elk bestand in PAGES wordt een pagina onder `analyse/` op de site. Relatieve links wijzen naar
bestanden in de repo: een link naar een ander gepubliceerd werkdocument wordt een link naar die
pagina, elke andere een link naar GitHub. Wie een werkdocument wijzigt, wijzigt dus de site.
"""

import sys
from pathlib import Path

from mkdocs.structure.files import File

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo import ROOT, absolute_links  # noqa: E402

# bronbestand in de repo -> pagina op de site
PAGES = {
    "analyse/beslisdocument.md": "analyse/beslisdocument.md",
    "analyse/use-cases.md": "analyse/use-cases.md",
    "analyse/validatie-use-cases.md": "analyse/validatie-use-cases.md",
    "analyse/regelgevend-kader.md": "analyse/regelgevend-kader.md",
    "analyse/thesaurus-voorstel.md": "analyse/begrippenvoorstel.md",
    "analyse/bronnen/regelgeving/README.md": "analyse/regelgeving.md",
    "analyse/vhp-afstemming.md": "analyse/vhp-afstemming.md",
    "analyse/bronnen/vhp/README.md": "analyse/vhp.md",
    "analyse/bronnen/vhp/velden.md": "analyse/vhp-velden.md",
}

# bronbestand -> pagina die een andere hook maakt; een link ernaar wordt een link naar die pagina
GENERATED = {
    "analyse/releaseplan.yml": "analyse/releaseplan.md",  # releaseplan.py
}


def _site_links(page):
    """Links vanaf `page` naar de andere gepubliceerde werkdocumenten."""
    here = Path(page).parent
    return {src: Path(dst).relative_to(here).as_posix()
            for src, dst in {**PAGES, **GENERATED}.items() if dst != page}


def on_files(files, config):
    for src, page in PAGES.items():
        path = ROOT / src
        text = absolute_links(path.read_text(encoding="utf-8"), path.parent, _site_links(page))
        files.append(File.generated(config, page, content=text))
    return files
