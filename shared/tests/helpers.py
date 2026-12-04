"""Shared test helpers: paths and imports for shared/scripts."""

import json
import os
import sys

TESTS = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.dirname(TESTS)
REPO = os.path.dirname(SHARED)
SCRIPTS = os.path.join(SHARED, "scripts")
DATA = os.path.join(SHARED, "data")
FIXTURES = os.path.join(TESTS, "fixtures")

if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)


def load_json(*parts):
    with open(os.path.join(*parts), encoding="utf-8") as handle:
        return json.load(handle)
