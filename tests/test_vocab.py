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

"""Every vocabulary line must be a plain phrase: ovos-workshop reads .voc
lines as templates, and one bad line (e.g. "code -> name", an unbalanced
angle bracket) makes the whole skill fail to load (0.0.6 did, in Emkay)."""
from pathlib import Path

LOCALE = Path(__file__).resolve().parents[1] / "locale"


def test_voc_lines_are_plain_phrases():
    bad = []
    for voc in LOCALE.glob("*/*.voc"):
        for n, line in enumerate(voc.read_text(encoding="utf-8").splitlines(), 1):
            if any(c in line for c in "<>{}") or "->" in line:
                bad.append(f"{voc.relative_to(LOCALE)}:{n}: {line}")
    assert not bad, "\n".join(bad)


def test_country_voc_has_only_countries():
    for voc in LOCALE.glob("*/Country.voc"):
        lines = voc.read_text(encoding="utf-8").splitlines()
        assert 150 < len(lines) < 260, f"{voc}: {len(lines)} lines"
