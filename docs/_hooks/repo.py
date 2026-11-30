"""Gedeelde hulpfuncties voor de hooks: de repo en links naar bestanden erin.

Geen hook zelf (staat niet in `hooks:` van mkdocs.yml); de hooks importeren dit bestand.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO_URL = "https://github.com/milieuinfo/inspectie"


def github_url(path, kind="blob"):
    """URL op GitHub van een pad in de repo (`kind`: blob, tree of raw)."""
    return f"{REPO_URL}/{kind}/main/{Path(path).resolve().relative_to(ROOT).as_posix()}"


def absolute_links(text, folder, site_pages=None):
    """Relatieve links in Markdown uit `folder` wijzen naar bestanden in de repo.

    Een link naar een bestand dat zelf op de site staat (`site_pages`: repo-pad -> link vanaf de
    pagina) wordt die pagina; elke andere link wordt een link naar GitHub. Een link naar een map
    wordt `tree`, een afbeelding `raw`."""
    site_pages = site_pages or {}

    def fix(match):
        bang, label, target = match.group(1), match.group(2), match.group(3)
        if re.match(r"^([a-z]+:|#|/)", target):
            return match.group(0)
        path, _, anchor = target.partition("#")
        resolved = (folder / path.replace("%20", " ")).resolve()
        try:
            repo_path = resolved.relative_to(ROOT).as_posix()
        except ValueError:
            return match.group(0)
        suffix = f"#{anchor}" if anchor else ""
        if repo_path in site_pages:
            return f"{bang}[{label}]({site_pages[repo_path]}{suffix})"
        kind = "tree" if resolved.is_dir() else ("raw" if bang else "blob")
        url = f"{REPO_URL}/{kind}/main/{repo_path.replace(' ', '%20')}{suffix}"
        return f"{bang}[{label}]({url})"

    return re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)", fix, text)
