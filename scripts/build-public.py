#!/usr/bin/env python3
"""Canonical Trace-TN public regeneration entrypoint.

This checks for active escalation disclosure holds before running the existing
candidate-page generator. Use this command for public regeneration work.
"""

from __future__ import annotations

import runpy
from pathlib import Path

from check_escalation_holds import assert_no_publication_holds
from check_rapid_prep import assert_rapid_prep_verified

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    assert_no_publication_holds(ROOT)
    assert_rapid_prep_verified(ROOT)
    runpy.run_path(str(ROOT / "scripts" / "build-candidate-pages.py"), run_name="__main__")


if __name__ == "__main__":
    main()
