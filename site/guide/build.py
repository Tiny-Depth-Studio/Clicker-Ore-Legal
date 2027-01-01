"""Content of the player guide pages, player_guide_<code>.html, one per language the game ships.

One set of balance numbers (numbers.py), one set of in-game proper names (names.py, generated from the game's
localization tables) and one prose dictionary per language under lang/. guide_parts() turns one language into the
page's title and sections; site/build_site.py renders them through the guide page shell every game site shares
(site/game_site.py), with the site's top bar, language menu and stylesheet.

A balance fix is a single edit in numbers.py and a rebuild; a wording fix touches exactly one language file.

Run:  python site/build_site.py      (python site/guide/build.py does the same)
"""

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import names as names_module
import render as render_module

LANGUAGES = [
    "en", "tr", "de", "fr", "es", "es_la", "it", "pl", "pt_br", "ru", "uk",
    "ja", "ko", "zh_hans", "zh_hant", "th", "id", "vi",
    "pt", "nl", "da", "no", "sv", "fi", "cs", "hu", "ro", "bg", "el", "ms",
]

_CACHE = {}


def load_language(code):
    if code not in _CACHE:
        _CACHE[code] = importlib.import_module("lang." + code).LANG
    return _CACHE[code]


def available_languages():
    return [code for code in LANGUAGES if os.path.exists(os.path.join(HERE, "lang", code + ".py"))]


def guide_parts(code):
    """Title, description, header text and sections of one language's guide page (HTML strings)."""
    lang = load_language(code)
    names = names_module.NAMES[code]
    values, locale, labels = render_module.build_tokens(lang, names)
    fill = render_module.fill
    sections = []
    for section in lang["sections"]:
        sections.append({
            "id": section["id"],
            "title": fill(section["title"], values),
            "dek": fill(section["dek"], values),
            "html": "\n      ".join(
                render_module.render_block(block, lang, values, names, locale, labels) for block in section["blocks"]),
        })
    return {
        "page_title": fill(lang["title"], values),
        "description": fill(lang["description"], values),
        "title_html": fill(lang["headline"], values),
        "lede_html": fill(lang["subtitle"], values),
        "note_html": fill(lang["footer"], values),
        "sections": sections,
    }


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(HERE))
    import build_site
    build_site.main()
