"""Rubrique d'un plugin : onglets Documentation / Changelog, icone et fiche Market.

Une rubrique de plugin rassemble sa documentation (index.md et ses pages
annexes) et ses journaux de modifications (changelog.md, changelog_beta.md).
Pour que la colonne de gauche reste lisible :

- les changelogs sont retires de la navigation : on y accede par l'onglet
  « Changelog » affiche en tete de chaque page du plugin, qui propose ensuite
  le choix entre la version stable et la beta ;
- chaque rubrique porte l'icone du plugin, a cote de son libelle.

En tete de page, overrides/partials/plugin-head.html affiche le fil d'Ariane,
les onglets et, s'il est connu, le lien vers la fiche du plugin sur le Market.

Ces informations sont fournies par le depot du plugin, au moment ou il publie
sa documentation (templates/plugin-repo/publish-docs.yml) :

    docs/<plugin>/icon.png   icone du plugin (plugin_info/<id>_icon.png)
    docs/<plugin>/.market    lien de la fiche Market, ou son seul numero

Les deux sont facultatifs. Sans icone publiee par le plugin, le site se rabat
sur docs/assets/icons/<plugin>.png ; sans fiche Market, le lien n'apparait pas.
"""

from __future__ import annotations

import logging
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from markupsafe import Markup, escape
from mkdocs.plugins import event_priority
from mkdocs.structure.nav import Link, Section
from mkdocs.structure.pages import Page

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from jeedom_docs import default_title, read_title  # noqa: E402

log = logging.getLogger("mkdocs.hooks.plugin_pages")

SOURCE_DOCS = Path(__file__).resolve().parent.parent / "docs"

MARKET_FILE = ".market"
MARKET_HOST = "market.jeedom.com"
MARKET_URL = "https://market.jeedom.com/index.php?v=d&p=market_display&id={id}"

ICON_NAME = "icon.png"
FALLBACK_ICONS = "assets/icons"

# Nom de fichier (sans suffixe de langue) -> type de page.
KINDS = {"changelog": "changelog", "changelog_beta": "beta"}

LABELS = {
    "fr": {"home": "Accueil", "doc": "Documentation", "changelog": "Changelog",
           "stable": "Stable", "beta": "Bêta", "market": "Fiche Market",
           "versions": "Version du changelog"},
    "en": {"home": "Home", "doc": "Documentation", "changelog": "Changelog",
           "stable": "Stable", "beta": "Beta", "market": "Market page",
           "versions": "Changelog version"},
    "de": {"home": "Startseite", "doc": "Dokumentation", "changelog": "Changelog",
           "stable": "Stabil", "beta": "Beta", "market": "Market-Seite",
           "versions": "Changelog-Version"},
    "es": {"home": "Inicio", "doc": "Documentación", "changelog": "Changelog",
           "stable": "Estable", "beta": "Beta", "market": "Ficha en el Market",
           "versions": "Versión del changelog"},
}

# Pages de chaque rubrique pour la langue en cours de construction :
# slug -> {"doc": Page, "changelog": Page, "beta": Page}.
_pages: dict[str, dict[str, Page]] = {}


def _slug(page: Page) -> str | None:
    parts = Path(page.file.src_uri).parts
    return parts[0] if len(parts) > 1 else None


def _kind(page: Page) -> str:
    """'doc', 'changelog' ou 'beta', d'apres le nom du fichier."""
    stem = Path(page.file.src_uri).name.split(".")[0]
    return KINDS.get(stem, "doc")


def _site_path(config) -> str:
    """Chemin du site sur son domaine ('/' ou '/projet/')."""
    path = urlsplit(config.get("site_url") or "/").path or "/"
    return path if path.endswith("/") else path + "/"


def icon_uri(slug: str, files) -> str | None:
    """Chemin (dans le site) de l'icone d'un plugin, ou None."""
    for candidate in (f"{slug}/{ICON_NAME}", f"{FALLBACK_ICONS}/{slug}.png"):
        if files.get_file_from_path(candidate):
            return candidate
    return None


def market_url(slug: str) -> str | None:
    """Lien de la fiche Market declare par le plugin, ou None."""
    candidate = SOURCE_DOCS / slug / MARKET_FILE
    if not candidate.is_file():
        return None
    for line in candidate.read_text(encoding="utf-8").splitlines():
        value = line.strip()
        if not value or value.startswith("#"):
            continue
        if re.fullmatch(r"\d+", value):
            return MARKET_URL.format(id=value)
        parts = urlsplit(value)
        if parts.scheme == "https" and parts.hostname == MARKET_HOST:
            return value
        # Simple information : en mode strict, un avertissement ferait echouer
        # la publication du site pour tous les plugins.
        log.info("%s/%s : lien Market ignore (%r), attendu un numero ou "
                    "une URL https://%s/", slug, MARKET_FILE, value, MARKET_HOST)
        return None
    return None


class IndexLink(Link):
    """Entree « Accueil » d'une rubrique, en tete de ses pages.

    Avec 'navigation.indexes', la page d'accueil d'un plugin est le libelle de
    la rubrique lui-meme : elle n'apparait pas parmi les pages de la rubrique,
    si bien qu'en arrivant sur un plugin aucune entree n'est surlignee. Ce
    lien la represente dans la liste.

    Le gabarit de Material decide du surlignage par 'nav_item == page', et
    masque la page d'accueil de la rubrique par 'item != index'. Les deux
    comparaisons sont donc definies separement : egal a la page d'accueil
    (surligne quand on y est), mais jamais « egal » au point d'etre masque.
    """

    def __init__(self, title: str, page: Page):
        super().__init__(title, page.url)
        self.page = page

    def __eq__(self, other):
        return other is self or other is self.page

    def __ne__(self, other):
        return other is not self

    __hash__ = Link.__hash__


def _decorate(section: Section, slug: str, files, config) -> None:
    """Pose l'icone du plugin devant le libelle de sa rubrique."""
    uri = icon_uri(slug, files)
    if not uri:
        return
    src = escape(_site_path(config) + uri)
    # Material affiche 'typeset.title' tel quel a la place du libelle.
    section.typeset = {"title": Markup(
        f'<img class="jd-nav-icon" src="{src}" alt="">'
        f"{escape(section.title)}"
    )}


@event_priority(-50)  # apres mkdocs-static-i18n, qui reconstruit la navigation
def on_nav(nav, config, files):
    """Retire les changelogs de la navigation et memorise les pages par plugin."""
    _pages.clear()
    for page in files.documentation_pages():
        if page.page is None:
            continue
        slug = _slug(page.page)
        if slug:
            _pages.setdefault(slug, {}).setdefault(_kind(page.page), page.page)
    # 'doc' designe la page d'accueil du plugin, pas une page annexe.
    for slug, pages in _pages.items():
        index = files.get_file_from_path(f"{slug}/index.md")
        if index and index.page:
            pages["doc"] = index.page

    for item in nav.items:
        if not isinstance(item, Section):
            continue
        pages = [child for child in item.children if isinstance(child, Page)]
        slug = _slug(pages[0]) if pages else None
        if not slug:
            continue
        item.children = [
            child for child in item.children
            if not (isinstance(child, Page) and _kind(child) != "doc")
        ]
        index = next((c for c in item.children if isinstance(c, Page) and c.is_index), None)
        if index is not None:
            language = config["theme"].get("language") or "fr"
            label = LABELS.get(language, LABELS["fr"])["home"]
            item.children.insert(0, IndexLink(label, index))
        _decorate(item, slug, files, config)
    return nav


def on_page_context(context, page, config, nav):
    """Expose aux gabarits la rubrique de plugin de la page."""
    slug = _slug(page)
    pages = _pages.get(slug or "")
    if not pages or "doc" not in pages:
        return context

    # Langue du build (une page non traduite garde la locale de son fichier).
    language = context.get("i18n_page_locale") or getattr(page.file, "locale", None) or "fr"
    section = next((a for a in reversed(page.ancestors) if isinstance(a, Section)), None)
    title = section.title if section else (read_title(SOURCE_DOCS / slug) or default_title(slug))

    context["jeedom_plugin"] = {
        "slug": slug,
        "title": title,
        "kind": _kind(page),
        "labels": LABELS.get(language, LABELS["fr"]),
        "doc": pages.get("doc"),
        "changelog": pages.get("changelog"),
        "beta": pages.get("beta"),
        "market": market_url(slug),
    }
    return context
