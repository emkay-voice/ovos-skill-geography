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

"""Maps of the countries, drawn as SVG from data/map.json (Natural Earth,
public domain - see tools/build_map.py and CREDITS.md).

    country_map("DNK")                       # Denmark in blue, its neighbours around it
    country_map("FRA", also=["ESP"])         # France blue, Spain white
    world_map(region="Africa", country="KEN")  # the world, Africa lit, Kenya marked

The maps are in Emkay's style: the land dark grey on black, the country the
picture is about in blue. A country too small to see (Monaco, Tuvalu) gets a
ring around it. No words are drawn by the map itself, so it is the same in
every language; the caller writes a name on it if it wants one.

All functions return an SVG body for a 400 x 400 picture that keeps to the
box `box` (x0, y0, x1, y1), by default 16, 56, 384, 336 - leaving room above
and below for what the caller adds.
"""
import base64
import json
import math
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "map.json"
LAND, EDGE, BLUE, WHITE, DARKBLUE = "#2b2b2b", "#555", "#22a7f0", "#fff", "#1b5a80"
BOX = (16, 56, 384, 336)


@lru_cache(maxsize=1)
def _data():
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    step = raw["step"]

    def decode(encoded):
        ring, x, y = [], 0, 0
        for i in range(0, len(encoded), 2):
            x += encoded[i]
            y += encoded[i + 1]
            ring.append((x / step, y / step))
        return ring

    countries = {k: [decode(r) for r in v["rings"]] for k, v in raw["countries"].items()}
    capitals = {k: v["capital"] for k, v in raw["countries"].items() if v.get("capital")}
    other = {k: [decode(r) for r in v] for k, v in raw["other"].items()}
    bounds = {}
    for k, rings in list(countries.items()) + list(other.items()):
        bounds[k] = [_ring_bounds(r) for r in rings]
    return countries, capitals, other, bounds


def _ring_bounds(ring):
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return min(xs), min(ys), max(xs), max(ys)


def has_map(cca3):
    return cca3 in _data()[0]


def capital_position(cca3):
    """[longitude, latitude] of the capital, or None."""
    return _data()[1].get(cca3)


def _shift(lon, centre):
    """The longitude moved by 360 degrees if that brings it nearer `centre` -
    for the countries across the date line (Russia, Fiji, Kiribati)."""
    while lon - centre > 180:
        lon -= 360
    while centre - lon > 180:
        lon += 360
    return lon


def _main_rings(code):
    """The rings that make up a country on its map: the biggest and the
    sizable ones near it - not French Guiana with France, nor Alaska and
    Hawaii with the USA - each with the longitude offset (0 or ±360) that
    puts it beside the biggest, across the date line if need be."""
    countries, _, _, bounds = _data()
    rings = countries.get(code, [])
    if not rings:
        return []
    areas = [_area(r) for r in rings]
    i_big = max(range(len(rings)), key=lambda i: areas[i])
    bx0, by0, bx1, by1 = bounds[code][i_big]
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    out = []
    for i, ring in enumerate(rings):
        x0, y0, x1, y1 = bounds[code][i]
        rcx = (x0 + x1) / 2
        off = _shift(rcx, cx) - rcx
        near = math.hypot(rcx + off - cx, (y0 + y1) / 2 - cy) <= 25
        if i == i_big or (areas[i] >= areas[i_big] * 0.02 and near):
            out.append((x0 + off, y0, x1 + off, y1))
    return out


def _country_bounds(codes):
    """Bounds around the main land of the countries (see _main_rings)."""
    boxes = []
    for code in codes:
        boxes += _main_rings(code)
    if not boxes:
        return None
    ref = (boxes[0][0] + boxes[0][2]) / 2
    xs, ys = [], []
    for x0, y0, x1, y1 in boxes:
        off = _shift((x0 + x1) / 2, ref) - (x0 + x1) / 2
        xs += [x0 + off, x1 + off]
        ys += [y0, y1]
    return min(xs), min(ys), max(xs), max(ys)


def _area(ring):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]))) / 2


class _View:
    """Longitude/latitude to the picture: equirectangular, with the longitude
    squeezed by cos(latitude) in the middle of the view so countries keep
    their shape."""

    def __init__(self, lon0, lat0, lon1, lat1, box=BOX, min_span=10.0, pad=0.25):
        clon, clat = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        self.kx = max(math.cos(math.radians(max(min(clat, 70), -70))), 0.35)
        w = max((lon1 - lon0) * self.kx, 0.01) * (1 + 2 * pad)
        h = max(lat1 - lat0, 0.01) * (1 + 2 * pad)
        if max(w, h) < min_span:
            f = min_span / max(w, h)
            w, h = w * f, h * f
        bw, bh = box[2] - box[0], box[3] - box[1]
        self.scale = min(bw / w, bh / h)
        self.clon, self.clat = clon, clat
        self.cx, self.cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        self.half_lon = bw / 2 / self.scale / self.kx
        self.half_lat = bh / 2 / self.scale
        self.box = box

    @property
    def digits(self):
        """Whole pixels are enough for a map of the world - and a lot smaller."""
        return 0 if self.scale * self.kx < 4 else 1

    def xy(self, lon, lat):
        lon = _shift(lon, self.clon)
        return (self.cx + (lon - self.clon) * self.kx * self.scale,
                self.cy - (lat - self.clat) * self.scale)

    def sees(self, b):
        x0, y0, x1, y1 = b
        if y1 < self.clat - self.half_lat or y0 > self.clat + self.half_lat:
            return False
        a, c = _shift((x0 + x1) / 2, self.clon), (x1 - x0) / 2
        return abs(a - self.clon) - c <= self.half_lon

    def path(self, ring, b):
        """The ring as a path, moved by 360 degrees as a whole when that
        brings it into view (never point by point, which would draw lines
        right across the map)."""
        centre = (b[0] + b[2]) / 2
        off = _shift(centre, self.clon) - centre
        out, last = [], None
        for lon, lat in ring:
            x = self.cx + (lon + off - self.clon) * self.kx * self.scale
            y = self.cy - (lat - self.clat) * self.scale
            pt = (round(x, self.digits), round(y, self.digits))
            if pt != last:
                out.append(f"{pt[0]:g} {pt[1]:g}")
                last = pt
        if len(out) < 3 or (self.digits == 0 and (b[2] - b[0]) * self.scale * self.kx < 1.5
                                and (b[3] - b[1]) * self.scale < 1.5):
            return ""
        return "M" + "L".join(out) + "Z"


def _land(view, code_colours, ring_codes=()):
    """Every country in view: land grey, the ones in `code_colours` coloured;
    a coloured country too small to see gets a ring around it."""
    countries, _, other, bounds = _data()
    plain, coloured, rings = [], [], ""
    for code, rs in list(countries.items()) + list(other.items()):
        if code == "ATA":
            continue
        for ring, b in zip(rs, bounds[code]):
            if not view.sees(b):
                continue
            d = view.path(ring, b)
            if not d:
                continue
            (coloured if code in code_colours else plain).append((code, d))
    clip = f'<clipPath id="mapbox"><rect x="{view.box[0]}" y="{view.box[1]}" width="{view.box[2] - view.box[0]}" height="{view.box[3] - view.box[1]}" rx="14"/></clipPath>'
    out = clip + '<g clip-path="url(#mapbox)">'
    out += (f'<path d="{"".join(d for _, d in plain)}" fill="{LAND}" stroke="{EDGE}" '
            f'stroke-width="1" fill-rule="nonzero"/>')
    for code, d in coloured:
        out += f'<path d="{d}" fill="{code_colours[code]}" stroke="{WHITE}" stroke-width="1.2"/>'
    out += "</g>"
    for code in ring_codes:
        b = _country_bounds([code])
        if not b:
            continue
        x0, y0 = view.xy(b[0], b[3])
        x1, y1 = view.xy(b[2], b[1])
        if max(abs(x1 - x0), abs(y1 - y0)) < 18:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            rings += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="13" stroke="{code_colours.get(code, BLUE)}" '
                      f'stroke-width="4" fill="none"/>')
    return out + rings


def country_map(cca3, also=(), capital=False, box=BOX, colour=BLUE, also_colour=WHITE):
    """The country in blue among its neighbours; `also` (other countries)
    coloured too and kept in view; the capital as a dot."""
    codes = [cca3] + [c for c in also if c != cca3]
    b = _country_bounds(codes)
    if not b:
        return ""
    view = _View(*b, box=box)
    colours = {c: also_colour for c in also}
    colours[cca3] = colour
    out = _land(view, colours, codes)
    if capital:
        pos = capital_position(cca3)
        if pos:
            x, y = view.xy(*pos)
            out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{WHITE}" stroke="#000" stroke-width="3"/>'
    return out


def capital_point(cca3, box=BOX, also=()):
    """Where country_map(cca3, also, box=box) draws the capital - for a
    caller that writes the capital's name next to it."""
    pos = capital_position(cca3)
    b = _country_bounds([cca3] + list(also))
    if not pos or not b:
        return None
    return _View(*b, box=box).xy(*pos)


def area_map(codes, highlight=None, box=BOX):
    """A region (Europe, Northern Africa...): its countries lit, one of them
    (`highlight`) in blue."""
    centres = {}
    for c in codes:
        main = _main_rings(c)
        if main:
            x0, y0, x1, y1 = main[0]
            centres[c] = ((x0 + x1) / 2, (y0 + y1) / 2)
    if not centres:
        return ""
    mx = sorted(v[0] for v in centres.values())[len(centres) // 2]
    my = sorted(v[1] for v in centres.values())[len(centres) // 2]
    # the bulk of the region: not all of Russia for Europe
    core = [c for c, (x, y) in centres.items() if math.hypot(_shift(x, mx) - mx, y - my) <= 40]
    b = _country_bounds(core or list(centres))
    view = _View(*b, box=box, pad=0.05)
    colours = {c: DARKBLUE for c in codes}
    if highlight:
        colours[highlight] = BLUE
    return _land(view, colours, [highlight] if highlight else [])


def world_map(region_codes=(), country=None, box=(10, 110, 390, 300)):
    """The whole world; the countries of a region lit, one country in blue
    with a ring around it."""
    view = _View(-170, -56, 190, 84, box=box, pad=0.0)
    view.kx = 1.0
    bw, bh = box[2] - box[0], box[3] - box[1]
    view.scale = min(bw / 360, bh / 140)
    view.clon, view.clat = 10, 14
    view.half_lon, view.half_lat = 180, 70
    colours = {c: DARKBLUE for c in region_codes}
    rings = []
    if country:
        colours[country] = BLUE
        rings = [country]
    out = _land(view, colours)
    for code in rings:
        b = _country_bounds([code])
        if b:
            x0, y0 = view.xy(b[0], b[3])
            x1, y1 = view.xy(b[2], b[1])
            r = max(abs(x1 - x0), abs(y1 - y0)) / 2 + 9
            out += (f'<circle cx="{(x0 + x1) / 2:.1f}" cy="{(y0 + y1) / 2:.1f}" r="{max(r, 11):.1f}" '
                    f'stroke="{WHITE}" stroke-width="3" fill="none"/>')
    return out


def svg(body, w=400, h=400):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<rect width="{w}" height="{h}" fill="#000"/>{body}</svg>\n')


def data_uri(picture):
    return "data:image/svg+xml;base64," + base64.b64encode(picture.encode("utf-8")).decode("ascii")


def text(x, y, s, size=24, fill=WHITE, anchor="middle", weight="normal"):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
            f'font-family="system-ui,sans-serif" font-weight="{weight}" text-anchor="{anchor}" '
            f'stroke="#000" stroke-width="4" paint-order="stroke">{s}</text>')
