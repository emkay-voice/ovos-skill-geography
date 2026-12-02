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
import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

_INIT_PATH = Path(__file__).resolve().parents[1] / "__init__.py"
_spec = importlib.util.spec_from_file_location("geography_skill", _INIT_PATH)
_module = importlib.util.module_from_spec(_spec)
sys.modules["geography_skill"] = _module
_spec.loader.exec_module(_module)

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
