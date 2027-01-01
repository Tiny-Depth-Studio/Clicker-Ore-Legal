"""Render the Clicker Ore site: the landing page in every game language, the player guides and 404.html.

Pages and layout come from site/game_site.py, the same file on every Tiny Depth Studio game site; this script only
gathers Clicker Ore's data:

  site/data/steam.json              store state, release date, platforms, genres, store art, screenshots, trailer
                                    (written by site/steam.py; images stay on Steam's CDN, versioned in the URL)
  site/data/store_text.json         the store page's short description and feature list per language
                                    (written by site/store_text.py from the marketing repository)
  site/data/updates_<language>.json the update notes in every game language; the shipped game reads these same files,
                                    so they never move
  site/guide/                       the player guide content (numbers, names, one prose file per language)
  site/data/i18n/common.json        page text every studio site shares, in every language

English is index.html; every other language is <code>/index.html. The guides are player_guide_<code>.html, the
addresses the game opens. assets/site.css is the shared base stylesheet plus the Clicker Ore theme.

Run:  python site/steam.py && python site/build_site.py
"""

import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "guide"))

import build as guide_build
import game_site
import i18n
import landing_style

SITE_URL = "https://tiny-depth-studio.github.io/Clicker-Ore-Legal/"
STEAM_IMAGE_HOSTS = [
    "https://shared.akamai.steamstatic.com",
    "https://cdn.akamai.steamstatic.com",
    "https://shared.fastly.steamstatic.com",
    "https://shared.cloudflare.steamstatic.com",
]
UPDATE_FILES = {
    "en": "english", "tr": "turkish", "de": "german", "fr": "french", "es": "spanish",
    "es_la": "spanish_latin_america", "it": "italian", "pl": "polish", "pt_br": "portuguese_brazil",
    "ru": "russian", "uk": "ukrainian", "ja": "japanese", "ko": "korean", "zh_hans": "chinese_simplified",
    "zh_hant": "chinese_traditional", "th": "thai", "id": "indonesian", "vi": "vietnamese",
    "pt": "portuguese", "nl": "dutch", "da": "danish", "no": "norwegian", "sv": "swedish", "fi": "finnish",
    "cs": "czech", "hu": "hungarian", "ro": "romanian", "bg": "bulgarian", "el": "greek", "ms": "malay",
}
FALLBACK_UPDATE_FILE = "english"


def load(name):
    return json.load(io.open(os.path.join(HERE, "data", name), encoding="utf-8"))


def news(codes, hub):
    result = {}
    for code in codes:
        name = "updates_{0}.json"
        own = name.format(UPDATE_FILES[code])
        lang = None
        if not os.path.exists(os.path.join(HERE, "data", own)):
            own = name.format(FALLBACK_UPDATE_FILE)
            lang = "en"
        entries = load(own)["entries"]
        entries = sorted(entries, key=lambda entry: entry["date"], reverse=True)
        result[code] = [{"title": entry["title"], "summary": entry.get("summary") or entry.get("subtitle", ""),
                         "date": entry["date"], "url": hub, "lang": lang} for entry in entries]
    return result


def media(data):
    tiles = []
    if data.get("trailer"):
        tiles.append({"thumb": data["trailer"]["thumb"], "full": data["app"]["store_url"], "trailer": True})
    tiles += [{"thumb": shot["thumb"], "full": shot["full"]} for shot in data.get("screenshots", [])]
    return tiles


def main():
    data = load("steam.json")
    app = data["app"]
    codes = guide_build.available_languages()
    site = i18n.Site(HERE, codes)
    hub = "https://steamcommunity.com/app/{0}/allnews/".format(app["id"])
    game = {
        "name": "Clicker Ore",
        "slug": "clicker-ore",
        "root": ROOT,
        "site_url": SITE_URL,
        "site": site,
        "guide_site": site,
        "guide_codes": codes,
        "store": {
            "url": app["store_url"],
            "live": True,
            "free": bool(app.get("is_free")),
            "coming_soon": False,
            "release": app.get("release_date", ""),
            "platforms": app.get("platforms", []),
            "genres": app.get("genres", []),
            "discussions": "https://steamcommunity.com/app/{0}/discussions/".format(app["id"]),
        },
        "header": app["header_image"],
        "image_hosts": STEAM_IMAGE_HOSTS,
        "chips": ["cloud"],
        "store_text": load("store_text.json")["clicker-ore"],
        "news": news(codes, hub),
        "news_hub": hub,
        "media": media(data),
    }
    game_site.build(game, landing_style.CSS)
    for code in codes:
        parts = guide_build.guide_parts(code)
        page = game_site.guide_page(game, site, code, parts["page_title"], parts["description"], parts["title_html"],
                                    parts["lede_html"], parts["sections"], parts["note_html"])
        i18n.write(ROOT, "player_guide_{0}.html".format(code), page)
    print("Clicker Ore: {0} landing pages, {0} guides, 404".format(len(codes)))


if __name__ == "__main__":
    main()
