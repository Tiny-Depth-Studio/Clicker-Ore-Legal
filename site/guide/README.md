# Player guide build

`player_guide_<code>.html` in the repository root is **generated**. Edit the files in
this folder, then rebuild - never hand-edit the HTML, the next build overwrites it.

```bash
python site/build_site.py    # write every page, the 18 player_guide_*.html included
```

The guide pages use the page shell every game site shares (`site/game_site.py`): the same top
bar, language menu, table of contents and stylesheet as the landing page.

## What lives where

| File | Holds |
| --- | --- |
| `numbers.py` | every balance number, verified against the game. One place to fix when balance changes. |
| `names.py` | **generated.** Skill, boss, pet, prestige, currency and store item names, per language, pulled from the game's own localization tables so the guide never invents a name the player does not see. |
| `lang/<code>.py` | the prose for one language: titles, paragraphs, bullets, callouts, table headers. |
| `render.py` | locale-aware number formatting, table generation, block rendering. |
| `build.py` | the language list and `guide_parts(code)`: one language's title, header text and sections. |

## Rules that keep the guide honest

- **Numbers never get typed into prose.** Language files use `{token}` placeholders that
  `numbers.py` fills, so a balance change is one edit plus a rebuild instead of 18 edits.
- **Names never get translated by hand.** They come from the game via `names.py`. If a name
  reads oddly, fix it in the game's localization table and regenerate `names.py`.
- **Number formatting follows the language.** Each `lang/<code>.py` declares a `locale`
  (`group` and `decimal`), so Turkish shows `100.000` and `0,5` while English shows
  `100,000` and `0.5`.
- **Store prices stay out.** Prices come from Steam at runtime in the player's own
  currency; the pack contents are listed, the price is not.
- **Spanish (Latin America) shares the European Spanish text** (`lang/es_la.py` copies
  `lang/es.py`), mirroring the game, which has no separate table for that locale either.

## Adding a language

1. Add the code to `LANGUAGES` in `build.py` (a studio code from `site/data/i18n/common.json`).
2. Regenerate `names.py` with the new language from the game project.
3. Copy `lang/en.py` to `lang/<code>.py`, translate, and set `locale`.
4. Map the code to its update notes file in `UPDATE_FILES` in `site/build_site.py`.
5. Run `python site/build_site.py`: the landing page, the language menu and the guide pick the
   new language up on their own.
