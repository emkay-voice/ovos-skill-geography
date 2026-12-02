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

"""Writes data/map.json, the outlines of the countries and where their
capitals are, from Natural Earth (public domain, naturalearthdata.com).
A data-prep script like data/build_data.py, not part of the shipped skill.

    python tools/build_map.py [folder with the Natural Earth GeoJSON]

Uses ne_50m_admin_0_countries and ne_50m_populated_places_simple from
github.com/nvkelso/natural-earth-vector (downloaded when no folder is given).
The outlines are simplified (Douglas-Peucker) and stored in steps of
1/STEP degree as whole numbers, so the file stays small enough for a browser.
"""
import json
import math
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
STEP = 20            # 1/20 degree
TOLERANCE = 0.06     # degrees, for the simplification
MIN_RING_AREA = 0.04  # square degrees; smaller islands are dropped (unless all a country has)


def load(folder, name):
    if folder:
        return json.loads((Path(folder) / f"{name}.geojson").read_text(encoding="utf-8"))
    with urllib.request.urlopen(SOURCE + f"{name}.geojson") as r:
        return json.loads(r.read().decode("utf-8"))


def _perp(p, a, b):
    (x, y), (x1, y1), (x2, y2) = p, a, b
    dx, dy = x2 - x1, y2 - y1
    if dx == dy == 0:
        return math.hypot(x - x1, y - y1)
    return abs(dy * x - dx * y + x2 * y1 - y2 * x1) / math.hypot(dx, dy)


def simplify(points, tol):
    """Douglas-Peucker, without recursion (long coastlines)."""
    if len(points) < 4:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        i, j = stack.pop()
        best, idx = 0.0, None
        for k in range(i + 1, j):
            d = _perp(points[k], points[i], points[j])
            if d > best:
                best, idx = d, k
        if idx is not None and best > tol:
            keep[idx] = True
            stack += [(i, idx), (idx, j)]
    return [p for p, k in zip(points, keep) if k]


def ring_area(ring):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]))) / 2


def encode(ring):
    """[x0, y0, dx1, dy1, ...] in 1/STEP degrees: first point, then steps."""
    out, px, py = [], 0, 0
    for x, y in ring:
        ix, iy = round(x * STEP), round(y * STEP)
        if out and ix == px and iy == py:
            continue
        out += [ix - px, iy - py]
        px, py = ix, iy
    return out


def rings_of(geometry):
    polys = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
    return [[tuple(p) for p in poly[0]] for poly in polys]  # outer rings only


def code_of(props):
    for key in ("ISO_A3_EH", "ISO_A3", "ADM0_A3"):
        v = props.get(key)
        if v and v != "-99":
            return v
    return props.get("ADM0_A3")


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else None
    ours = {c["cca3"]: c for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf-8"))}
    countries, other = {}, {}
    for f in load(folder, "ne_50m_admin_0_countries")["features"]:
        code = code_of(f["properties"])
        rings = rings_of(f["geometry"])
        biggest = max(rings, key=ring_area)
        kept = []
        for ring in rings:
            if ring is not biggest and ring_area(ring) < MIN_RING_AREA:
                continue
            tol = TOLERANCE if ring_area(ring) > 1 else TOLERANCE / 3
            simple = simplify(ring, tol)
            if len(simple) >= 4:
                kept.append(encode(simple))
        if not kept:
            # a few islands (Tuvalu, Nauru): keep the biggest as it is, or
            # a small diamond where it is, so the map can ring it
            if len(biggest) >= 4 and len(set(encode(biggest)[2:])) > 1:
                kept.append(encode(biggest))
            else:
                x = sum(p[0] for p in biggest) / len(biggest)
                y = sum(p[1] for p in biggest) / len(biggest)
                d = 1 / STEP
                kept.append(encode([(x, y + d), (x + d, y), (x, y - d), (x - d, y), (x, y + d)]))
        target = countries if code in ours else other
        target.setdefault(code, []).extend(kept)
    capitals = {}
    for f in load(folder, "ne_50m_populated_places_simple")["features"]:
        p = f["properties"]
        if p.get("featurecla") not in ("Admin-0 capital", "Admin-0 capital alt"):
            continue
        code = p.get("adm0_a3")
        if code not in ours:
            continue
        official = [c.lower() for c in ours[code].get("capital", [])]
        here = [round(p["longitude"], 2), round(p["latitude"], 2)]
        if code not in capitals or p["name"].lower() in official[:1]:
            capitals[code] = here
    missing = sorted(set(ours) - set(countries))
    out = {
        "_notes": ["Natural Earth 1:50m admin-0 countries and populated places (public domain).",
                   "rings: [x0, y0, dx, dy, ...] in 1/step degrees (longitude, latitude).",
                   "Made by tools/build_map.py."],
        "step": STEP,
        "countries": {k: {"rings": v, "capital": capitals.get(k)} for k, v in sorted(countries.items())},
        "other": dict(sorted(other.items())),
    }
    path = ROOT / "data" / "map.json"
    path.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"{path.name}: {path.stat().st_size // 1024} kB, {len(countries)} countries, "
          f"{len(capitals)} capitals, {len(other)} other; without outline: {missing}")


if __name__ == "__main__":
    main()
