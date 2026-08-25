#!/usr/bin/env python3
"""Validate Rapid Prep (Pass 0) records in research/in-progress/.

This script enforces the mandatory Rapid Prep self-verification gate defined in
RAPID-PREP.md. It verifies that every Pass 0 candidate research file has completed
independent verification, contains required structured fields, exact source URLs,
and a valid verification audit block.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
IN_PROGRESS = ROOT / "research" / "in-progress"

GENERIC_SOCIAL_DOMAINS = {
    "facebook.com",
    "www.facebook.com",
    "m.facebook.com",
    "twitter.com",
    "www.twitter.com",
    "x.com",
    "www.x.com",
    "instagram.com",
    "www.instagram.com",
    "tiktok.com",
    "www.tiktok.com",
}

# Central official active registries that list multiple missing persons on a single page
ALLOWED_CENTRAL_REGISTRY_PATHS = {
    "/tbi/tennessees-missing-children/active-missing-child-alerts.html",
    "/tbi/tennessees-missing-children/active-missing-adult-alerts.html",
    "/tbi/tennessees-missing-children/tennessee-s-missing-children.html",
}


def is_generic_url(url: str) -> tuple[bool, str]:
    """Check if a URL is generic / non-specific provenance."""
    cleaned = url.strip().strip("<>\"'").strip()
    parsed = urlparse(cleaned)

    if not parsed.scheme or not parsed.netloc:
        return True, "missing scheme or network location"

    domain = parsed.netloc.lower()
    path = parsed.path.rstrip("/")
    query = parsed.query

    # Social media homepages / generic domains without specific posts
    if domain in GENERIC_SOCIAL_DOMAINS:
        if not path or path in ("", "/"):
            return True, f"generic social media root URL: {url}"

    # Clearinghouse root / generic index URLs without specific case path
    if "namus.nij.ojp.gov" in domain or "namus.gov" in domain:
        if not path and not query:
            return True, f"generic NamUs root URL: {url}"
        if path in ("", "/") and not query:
            return True, f"generic NamUs root URL: {url}"

    if "charleyproject.org" in domain:
        if not path.startswith("/case"):
            return True, f"generic Charley Project URL (missing /case/): {url}"

    if "missingkids.org" in domain:
        if not path or path in ("", "/"):
            return True, f"generic NCMEC root URL: {url}"

    # Bare domain / root path with no query parameters
    if (not path or path in ("", "/")) and not query:
        return True, f"bare domain / generic root homepage URL: {url}"

    return False, ""


def validate_rapid_prep_file(path: Path) -> list[str]:
    """Validate a single Rapid Prep file and return list of validation errors."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines:
        return ["File is empty"]

    title = lines[0].strip()
    # Only validate files identified as Pass 0 / Rapid Prep
    if "Rapid Prep (Pass 0)" not in title and "Pass 0" not in title:
        return []

    errors: list[str] = []

    # 1. Verification status header
    if not re.search(r"^-\s+(?:\*\*)?Verification status:(?:\*\*)?\s*`?pass_0_verified`?", text, re.M | re.I):
        errors.append("Missing or invalid 'Verification status: pass_0_verified'")

    # 2. Source log section
    if not re.search(r"^##\s+.*Source log", text, re.M | re.I):
        errors.append("Missing '## Source log' section header")

    # 3. Source blocks (SRC####)
    source_blocks = re.findall(r"(###\s+SRC\d+.*?\n(?=(?:###\s+SRC\d+|##\s+|\Z)))", text, re.S)
    if not source_blocks:
        errors.append("No '### SRC####' entries found in Source log")
    else:
        for sb in source_blocks:
            src_id_match = re.search(r"###\s+(SRC\d+)", sb)
            src_id = src_id_match.group(1) if src_id_match else "SRC????"

            # Publisher / Agency
            if not re.search(r"^-\s+(?:\*\*)?(?:Publisher\s*/\s*Agency|Publisher|Agency):(?:\*\*)?", sb, re.M | re.I):
                errors.append(f"{src_id}: missing 'Publisher / Agency'")

            # Source type
            if not re.search(r"^-\s+(?:\*\*)?Source type:(?:\*\*)?", sb, re.M | re.I):
                errors.append(f"{src_id}: missing 'Source type'")

            # Exact URL
            url_match = re.search(r"^-\s+(?:\*\*)?(?:URL|Exact URL):(?:\*\*)?\s*(\S+)", sb, re.M | re.I)
            if not url_match:
                errors.append(f"{src_id}: missing exact 'URL'")
            else:
                url = url_match.group(1).strip()
                is_gen, gen_reason = is_generic_url(url)
                if is_gen:
                    errors.append(f"{src_id}: generic/invalid URL ({gen_reason})")

            # Published / Updated date metadata
            if not re.search(
                r"^-\s+(?:\*\*)?(?:Published\s*/\s*Updated|Published|Updated|Document dating|Published / Created):(?:\*\*)?",
                sb,
                re.M | re.I,
            ):
                errors.append(f"{src_id}: missing 'Published / Updated' date metadata")

            # Supported facts
            if not re.search(
                r"(?:^-\s+(?:\*\*)?Supported facts:(?:\*\*)?|\*\*Relevant factual notes\*\*|^-\s+Supported facts:)",
                sb,
                re.M | re.I,
            ):
                errors.append(f"{src_id}: missing 'Supported facts'")

    # 4. Discrepancies section
    if not re.search(r"^##\s+Discrepancies", text, re.M | re.I):
        errors.append("Missing '## Discrepancies / items requiring verification' section")

    # 5. Questions for deeper research section
    if not re.search(r"^##\s+(?:Questions for deeper research|Open questions)", text, re.M | re.I):
        errors.append("Missing '## Questions for deeper research' section")

    # 6. Pass 0 verification audit section
    if not re.search(r"^##\s+Pass 0 verification audit", text, re.M | re.I):
        errors.append("Missing '## Pass 0 verification audit' section")

    # 7. Verification result: PASS or PASS WITH ...
    if not re.search(
        r"^-\s+(?:\*\*)?(?:Verification result|Audit result):(?:\*\*)?\s*`?PASS(?:\s+WITH\s+[A-Z0-9\s/_-]+)?`?",
        text,
        re.M | re.I,
    ):
        errors.append("Missing or invalid 'Verification result: PASS' (or PASS WITH ...)")

    # 8. Publication gate
    if not re.search(r"^-\s+(?:\*\*)?Publication gate:(?:\*\*)?", text, re.M | re.I):
        errors.append("Missing '- **Publication gate:**' statement in Pass 0 audit")

    return errors


def check_all_rapid_prep_files(root: Path = ROOT) -> dict[Path, list[str]]:
    """Scan all candidate files and return a dict of {path: [errors]} for failing files."""
    in_prog = root / "research" / "in-progress"
    if not in_prog.exists():
        return {}

    failures: dict[Path, list[str]] = {}
    for path in sorted(in_prog.glob("CAND*.md")):
        file_errors = validate_rapid_prep_file(path)
        if file_errors:
            failures[path] = file_errors

    return failures


def assert_rapid_prep_verified(root: Path = ROOT) -> None:
    """Raise SystemExit if any Rapid Prep files fail validation."""
    failures = check_all_rapid_prep_files(root)
    if not failures:
        return

    details = []
    for path, errors in sorted(failures.items()):
        rel_path = path.relative_to(root)
        err_list = "\n    - ".join(errors)
        details.append(f"  - {rel_path}:\n    - {err_list}")

    formatted_details = "\n".join(details)
    raise SystemExit(
        "Trace-TN Rapid Prep verification gate failed: one or more Pass 0 files have structural or verification errors.\n"
        f"{formatted_details}\n"
        "See RAPID-PREP.md for requirements and correct all issues before proceeding."
    )


def main() -> None:
    in_prog = ROOT / "research" / "in-progress"
    if not in_prog.exists():
        print("No research/in-progress directory found.")
        sys.exit(0)

    total_scanned = 0
    failures = check_all_rapid_prep_files(ROOT)

    for path in sorted(in_prog.glob("CAND*.md")):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        if lines and ("Rapid Prep (Pass 0)" in lines[0] or "Pass 0" in lines[0]):
            total_scanned += 1

    if failures:
        print(f"Rapid Prep verification gate: FAILED ({len(failures)} failed files out of {total_scanned} scanned)")
        for path, errors in sorted(failures.items()):
            print(f"  - {path.relative_to(ROOT)}:")
            for err in errors:
                print(f"      * {err}")
        sys.exit(1)
    else:
        print(f"Rapid Prep verification gate: clear ({total_scanned} Pass 0 files verified).")


if __name__ == "__main__":
    main()
