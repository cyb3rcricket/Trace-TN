#!/usr/bin/env python3
"""Fail public-generation work when a Trace-TN escalation hold is active.

Escalation records live in research/escalations/*.md. README.md and TEMPLATE.md
are ignored. A record blocks public generation when its status is one of the
blocking statuses below or when it explicitly sets Public disclosure hold: yes.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ESCALATIONS = ROOT / "research" / "escalations"

BLOCKING_STATUSES = {"review_required", "referral_recommended", "referred"}
FIELD_RE = re.compile(r"^-\s+\*\*(.+?):\*\*\s*(.*)$")


def clean_value(value: str) -> str:
    return value.strip().strip("`").strip()


def read_fields(path: Path) -> dict[str, str]:
    fields: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        match = FIELD_RE.match(raw_line.strip())
        if not match:
            continue
        key = match.group(1).strip().casefold()
        fields[key] = clean_value(match.group(2))
    return fields


def active_holds(root: Path = ROOT) -> list[tuple[Path, str, str]]:
    escalation_dir = root / "research" / "escalations"
    if not escalation_dir.exists():
        return []

    holds: list[tuple[Path, str, str]] = []
    for path in sorted(escalation_dir.glob("*.md")):
        if path.name in {"README.md", "TEMPLATE.md"}:
            continue

        fields = read_fields(path)
        status = fields.get("escalation status", "").casefold()
        disclosure_hold = fields.get("public disclosure hold", "").casefold()

        if status in BLOCKING_STATUSES or disclosure_hold in {"yes", "true", "1"}:
            holds.append((path, status or "unspecified", disclosure_hold or "unspecified"))

    return holds


def assert_no_publication_holds(root: Path = ROOT) -> None:
    holds = active_holds(root)
    if not holds:
        return

    details = "\n".join(
        f"  - {path.relative_to(root)}: status={status}, public_disclosure_hold={hold}"
        for path, status, hold in holds
    )
    raise SystemExit(
        "Trace-TN publication stopped: an escalation disclosure hold is active.\n"
        f"{details}\n"
        "Review ESCALATION.md and clear the hold through human review before regenerating public output."
    )


def main() -> None:
    assert_no_publication_holds(ROOT)
    print("Escalation publication gate: clear (no active disclosure holds).")


if __name__ == "__main__":
    main()
