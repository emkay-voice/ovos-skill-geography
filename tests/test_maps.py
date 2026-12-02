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

"""The maps (maps.py, data/map.json) and the map an answer shows."""
import base64
import re
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from ovos_skill_geography import ALL_COUNTRY_CODES, CORE_DATA
from ovos_skill_geography.maps import (area_map, capital_position, country_map, has_map, svg,
                                       world_map)


def test_every_country_has_an_outline():
    assert all(has_map(c) for c in ALL_COUNTRY_CODES)


def test_almost_every_capital_has_a_place():
    missing = [c for c in ALL_COUNTRY_CODES if not capital_position(c)]
    assert len(missing) <= 3, missing


@pytest.mark.parametrize("cca3", ["DNK", "RUS", "FJI", "KIR", "TUV", "MCO", "USA", "CHL", "NZL"])
def test_country_maps_are_well_formed_and_in_the_picture(cca3):
    body = country_map(cca3, also=CORE_DATA[cca3]["borders"], capital=True)
    ET.fromstring(svg(body))
    coloured = re.findall(r'<path d="([^"]+)" fill="#22a7f0"', body)
    assert coloured or 'stroke="#22a7f0"' in body  # the country, or a ring around a tiny one
    for d in coloured:
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", d)]
        assert numbers and all(-200 < n < 600 for n in numbers), cca3


def test_no_line_runs_across_the_map():
    """Rings across the date line are moved as a whole, so no edge of a path
    jumps more than half the picture."""
    for cca3 in ("RUS", "FJI", "USA", "KIR"):
        for d in re.findall(r'd="(M[^"]+)"', country_map(cca3)):
            for part in d.split("M")[1:]:
                pts = [tuple(map(float, p.split())) for p in part.rstrip("Z").split("L") if p.strip()]
                for (x1, _), (x2, _) in zip(pts, pts[1:]):
                    assert abs(x2 - x1) < 200, cca3


def test_world_and_area_maps():
    africa = [c for c, d in CORE_DATA.items() if d["region"] == "Africa"]
    ET.fromstring(svg(world_map(africa, "KEN")))
    europe = [c for c, d in CORE_DATA.items() if d["region"] == "Europe"]
    ET.fromstring(svg(area_map(europe, "DEU")))


def _screen(monkeypatch, skill, connected=True, settings=None):
    gui = MagicMock()
    gui.connected = connected
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", settings or {}, raising=False)
    skill.speak_dialog = MagicMock()
    return gui


def _picture(gui):
    image = [c.args[1] for c in gui.__setitem__.call_args_list if c.args[0] == "image"][-1]
    return base64.b64decode(image.split(",", 1)[1]).decode()


def test_the_capital_answer_shows_the_country_and_its_capital(skill, monkeypatch):
    gui = _screen(monkeypatch, skill)
    skill.handle_capital_of(MagicMock(data={"country": "France"}))
    gui.show_page.assert_called_once_with("SYSTEM_ImageFrame", override_idle=20)
    picture = _picture(gui)
    assert ">France<" in picture and ">Paris<" in picture
    skill.speak_dialog.assert_called_once()


def test_the_continent_answer_shows_the_world(skill, monkeypatch):
    gui = _screen(monkeypatch, skill)
    skill.handle_continent_of(MagicMock(data={"country": "Kenya"}))
    assert ">Africa<" in _picture(gui)


@pytest.mark.parametrize("connected,settings", [(False, {}), (True, {"show_pictures": False})])
def test_no_map_without_a_screen_or_with_pictures_off(skill, monkeypatch, connected, settings):
    gui = _screen(monkeypatch, skill, connected, settings)
    skill.handle_capital_of(MagicMock(data={"country": "France"}))
    gui.show_page.assert_not_called()
    skill.speak_dialog.assert_called_once()
