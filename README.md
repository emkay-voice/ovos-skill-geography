# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-geography/main/icon.png' card_color='#DB4062' width='50' height='50' style='vertical-align:bottom'/> Geography

Geography facts for the 194 independent UN member states - capital,
continent/region, land borders, area, currency, and official
language(s). Fully offline: all data is bundled as static JSON, no
external lookups at runtime. Available in all of Emkay's languages:
English, Danish, German, Spanish, French, Italian, Dutch, Portuguese
(Brazil and Portugal), Catalan, Galician and Basque.

It is made for [Emkay](https://github.com/emkay-voice/emkay), OpenVoiceOS in
the browser, and works on any [OpenVoiceOS](https://openvoiceos.org).

[![Build](https://github.com/emkay-voice/ovos-skill-geography/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-skill-geography/actions/workflows/publish.yml)
[![PyPI version](https://img.shields.io/pypi/v/ovos-skill-geography.svg)](https://pypi.org/project/ovos-skill-geography/)

- [Facts](#facts)
- [On a screen](#on-a-screen)
- [Usage](#usage)
- [A utility skill, not an educational one](#a-utility-skill-not-an-educational-one)
- [Data sourcing and licensing](#data-sourcing-and-licensing)
- [Known simplifications](#known-simplifications)
- [Install](#install)
- [Development](#development)

## Facts

- `"what is the capital of France"` - handles multi-capital countries
  (only South Africa in this dataset) by naming all of them.
- `"what continent is Kenya in"`
- `"what countries border Germany"` - explicit "doesn't share a
  border" response for island nations.
- `"how big is Brazil"` - area in square kilometers.
- `"what currency does Japan use"`
- `"what language do they speak in Egypt"` - handles countries with
  multiple official languages.
- `"tell me about Afghanistan"` - a combined overview in one sentence
  (continent, capital, and borders together) - shares its
  sentence-builder with `ovos-skill-geography-practice`'s teach mode,
  see DEVELOPMENT.md.

## On a screen

With a screen (Emkay, a Mark II, any OVOS GUI) every answer shows the
country on a map: its name on top, the country in blue among its
neighbours and the capital as a dot. "What is the capital of France" names
Paris on the map, "what continent is Kenya in" shows the world with Africa
lit, "what countries border Germany" lights them, and the area, currency or
languages are written under the map. A country too small to see (Monaco,
Tuvalu) gets a ring around it.

<p align="center"><img src="https://raw.githubusercontent.com/emkay-voice/ovos-skill-geography/main/docs/maps.svg" width="900" alt="Five maps: France with Paris marked; the world with Africa lit and Kenya ringed; Germany in blue with its neighbours lit; Japan with its currency under it; Monaco ringed on the coast."></p>

The maps are drawn by the skill (`maps.py`) from Natural Earth outlines
bundled in `data/map.json` (public domain, about 160 kB) - nothing is
fetched. Turn them off with the `show_pictures` setting.
[ovos-skill-geography-practice](https://github.com/emkay-voice/ovos-skill-geography-practice)
draws its quizzes with the same maps.

## Usage
```
"what is the capital of France"
"what continent is Kenya in"
"what countries border Germany"
"how big is Brazil"
"what currency does Japan use"
"what language do they speak in Egypt"
"hvad er hovedstaden i Frankrig"          (Danish)
"hvor stort er Brasilien"                 (Danish)
"was ist die hauptstadt von Frankreich"   (German)
"welche währung hat Japan"                (German)
"quelle est la capitale de la France"     (French)
"quelle langue parle-t-on en Égypte"      (French)
"cuál es la capital de Francia"           (Spanish)
"qué moneda usa Japón"                    (Spanish)
```

## A utility skill, not an educational one

This provides FACTS on demand - it doesn't quiz or teach.
[ovos-skill-geography-practice](https://github.com/emkay-voice/ovos-skill-geography-practice)
depends on this package directly (imports its data and lookup
functions) for its quiz mode, the same relationship
`ovos-skill-unit-practice` has with `ovos-skill-convert`.

Fixed intents are the primary path - this package's curated offline
dataset should always be authoritative for its own domain, not
compete on a confidence score against online knowledge skills (e.g.
Wolfram Alpha) for the same question. A narrow Common Query safety
net also exists (`handle_common_query()`) for when the platform's
own routing sends a question elsewhere before our intent gets a
chance - found via live testing, see DEVELOPMENT.md.

## Data sourcing and licensing

Country/capital/region/border/area/currency/language data from
[mledoze/countries](https://github.com/mledoze/countries)
(ODbL-1.0), trimmed to the 194 independent UN member states. Country/
currency/language names in da/de/fr/es come from Unicode CLDR (via
Babel + pycountry, used only as one-off data-generation tools, not
runtime dependencies). Region/subregion names are hand-translated.
**Full attribution and licensing details: [CREDITS.md](https://github.com/emkay-voice/ovos-skill-geography/blob/main/CREDITS.md)**,
including a note on a similar prior skill
([OVOSHatchery/ovos-skill-countries](https://github.com/OVOSHatchery/ovos-skill-countries))
that doesn't work today (dead API since 2021) and why this is a
fresh build rather than a fix to that one.

## Known simplifications

- **Capital names in da/de/fr/es are partial, best-effort** - no
  CLDR-equivalent source exists for city names. See CREDITS.md.
- **Language name coverage is ~86-89%** (CLDR + pycountry) - the
  remainder (obscure regional/minority languages) fall back to the
  source dataset's own English name rather than a guessed translation.
- **Spoken country names with a leading article** ("la France", "die
  Türkei") are handled with a simple prefix-strip
  (`ARTICLE_PREFIXES` in `__init__.py`), not full grammatical parsing.
- **No population or timezone data** - population figures go stale
  quickly; timezone isn't in the current source dataset's schema at
  all (see CREDITS.md).
- **Scope is 194 independent UN member states only.**

## Without the control panel

The settings are in `~/.config/mycroft/skills/ovos-skill-geography.emkay-voice/settings.json`:

| Setting | Default | What it does |
|---|---|---|
| `show_pictures` | `true` | Show pictures on the screen |

For example, with the maps turned off:

```json
{
  "show_pictures": false
}
```

OpenVoiceOS makes the file the first time the skill runs: add your line inside its `{ }` and keep
the rest. Changes work at once.

## Install
```bash
pip install ovos-skill-geography
```

## Development

See [DEVELOPMENT.md](https://github.com/emkay-voice/ovos-skill-geography/blob/main/DEVELOPMENT.md).

## Category
**Information**

## Tags
#geography #reference #capitals #countries

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-geography/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
