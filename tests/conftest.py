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

"""Shared pytest fixtures for the geography skill test suite."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# the package is installed (pip install -e .), so its own modules (figures.py)
# import as they do on a device
import ovos_skill_geography as _module  # noqa: E402
sys.modules["geography_skill"] = _module  # the tests' own name for it

Geography = _module.Geography


@pytest.fixture
def skill(monkeypatch):
    s = Geography.__new__(Geography)
    s.log = MagicMock()
    s.skill_id = "ovos-skill-geography.test"
    s.status = MagicMock()
    s._bus = MagicMock()
    monkeypatch.setattr(Geography, "lang", "en-us", raising=False)
    s.res_dir = str(Path(__file__).resolve().parents[1])
    s._lang_resources = {}
    return s
