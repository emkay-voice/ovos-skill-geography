# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Writes docs/maps.svg: what some answers show on a screen, for the README.
Needs the skill installed (pip install -e .).

    python tools/sheet.py [lang]
"""
import sys
from pathlib import Path

from ovos_skill_geography import capital_entry, currency_names_for, map_picture

ROOT = Path(__file__).resolve().parents[1]


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "en-us"
    bodies = [
        map_picture("FRA", "capital", lang, capital_entry("FRA", lang)["primary"]),
        map_picture("KEN", "continent", lang),
        map_picture("DEU", "borders", lang),
        map_picture("JPN", "about", lang, ", ".join(currency_names_for("JPN", lang))),
        map_picture("MCO", "about", lang),
    ]
    size, gap = 260, 16
    cells = "".join(
        f'<g transform="translate({i * (size + gap)} 0) scale({size / 400})">'
        f'<rect width="400" height="400" rx="28" fill="#000" stroke="#333" stroke-width="4"/>{b}</g>'
        for i, b in enumerate(bodies))
    width = len(bodies) * (size + gap) - gap
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {size}" fill="none" '
           f'stroke-linecap="round" stroke-linejoin="round">{cells}</svg>\n')
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "maps.svg").write_text(out, encoding="utf-8")
    print("docs/maps.svg:", len(bodies), "maps,", len(out) // 1024, "kB")


if __name__ == "__main__":
    main()
