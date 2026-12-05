# Clicker Ore site

Game site for Clicker Ore, served by GitHub Pages at https://tiny-depth-studio.github.io/Clicker-Ore-Legal/
(project page under the studio domain, same layout as `Button-Islands-Legal` and `Pixel-Glitch-Legal`).
Shipped game builds read the privacy policy, the terms, `player_guide_<code>.html` and `site/data/updates_<language>.json`
from here, so the address and those file names must not move.

The site comes in the 18 languages the game ships. English is `index.html`; every other language is
`<code>/index.html`, and the guides are `player_guide_<code>.html`. A flag menu in the top bar switches language.
The privacy policy and terms stay in English.

`index.html`, `<code>/index.html`, `404.html`, `player_guide_<code>.html` and `assets/site.css` are **generated**;
never hand-edit them, the next build overwrites them. `site/data/updates_*.json` is written by the game repository's
`Tools/UpdateNewsBuilder`.

```bash
python site/steam.py         # store data, art and screenshots -> site/data/steam.json
python site/store_text.py    # store description + feature list per language, from the marketing repository
python site/build_site.py    # render every landing page, every guide, 404.html and assets/site.css
```

## What lives where

| File | Holds |
| --- | --- |
| `site/steam.py` | the only place that talks to Steam. Writes `data/steam.json`. |
| `site/data/steam.json` | **generated, committed.** Store copy, artwork URLs, the six newest announcements. Committed so a build works with no network. |
| `site/store_text.py` | reads the store page text (short description, feature list) per language from `../Tiny-Depth-Studio-Marketing/ClickerOre/StoreText/` into `data/store_text.json` (**generated, committed**). Run it by hand after the store text changes. |
| `site/build_site.py` | gathers Clicker Ore's data and renders every page through `site/game_site.py`. `404.html` is what Pages serves for any missing path under the site. |
| `site/game_site.py` | the page layout of every Tiny Depth Studio game site (head, top bar, hero, features, updates, media, guide, legal, footer, guide pages). The same file in all three `<Game>-Legal` repositories: change it in all three together. |
| `site/i18n.py`, `site/data/i18n/common.json` | languages, dates and the page text every studio site shares, in every language; the same files in all four site repositories. A build fails when a language misses a key, so no page mixes two languages. |
| `site/base_style.py` | the studio's base stylesheet, the same file on every Tiny Depth Studio site (layout, type scale, top bar, language menu, hero, buttons, cards, grids, guide, footer). Change it in all four site repositories together. |
| `site/landing_style.py` | the Clicker Ore theme on top of the base. |
| `site/data/updates_<language>.json` | **generated, committed** by `../Clicker-Ore-Game/Tools/UpdateNewsBuilder` from the patch notes in the marketing repository. The game's in-game news panel downloads them; never rename or move them. |
| `site/guide/` | the player guide generator: prose per language, balance numbers, names from the game (`site/guide/README.md`). |

## Why the data is baked in

Neither `ISteamNews/GetNewsForApp` nor `store/api/appdetails` sends an
`Access-Control-Allow-Origin` header, so a static page cannot fetch them from the
browser - the request dies in CORS. Fetching at build time also means the page stays
up if Steam's API is briefly down, and there is no key or proxy to keep alive.

## How it stays current

`.github/workflows/steam-refresh.yml` runs twice a day (05:17 and 17:17 UTC), on every
push that touches `site/`, and on demand from the Actions tab
(`workflow_dispatch`). It fetches, rebuilds and commits **only when something actually
changed** - `steam.py` writes no fetch timestamp, so an unchanged feed produces an
unchanged file and no commit.

The updates section of every landing page shows the newest notes from
`site/data/updates_<language>.json`, in the page's language, and links to the Steam news
hub. A new patch note is on the site as soon as those files are pushed.

## Security

The pages ship no JavaScript. Every page (landing, 404, guides, privacy policy and terms)
carries a Content-Security-Policy `<meta>`: no script, no forms, no `<base>`, images only
from this site, the studio's flags and Steam's CDN. The generated pages load one stylesheet,
`assets/site.css`, and allow styles from this origin only (`style-src 'self'`). The two
hand-written legal pages keep their own inline `<style>` block. The generated policy lives
in `site/game_site.py`.

Workflow actions are pinned to commit SHAs; Dependabot (`.github/dependabot.yml`)
proposes updates monthly.

## Notes

- **Artwork is hotlinked** from Steam's CDN. Those URLs carry a version stamp, so a fetch
  picks up new store art without adding binaries here.
- The trailer is a thumbnail linking to the store page: Steam only serves DASH and HLS
  manifests for it, which a plain `<video>` tag cannot play.
- The flags in the language menu are served by the studio site (`/assets/flags/<code>.svg`
  on the same domain), so this repository keeps none.
- The app id lives in `steam.py` (`APP_ID = 3810540`).
