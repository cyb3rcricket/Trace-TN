#!/usr/bin/env python3
"""Validate Primary Source Pass 1 records in research/in-progress/.

This script enforces the Pass 1 verification gate. It verifies that every Pass 1
candidate research file has completed independent verification, contains required
structured sections, correct source taxonomy classifications, reproducible exact URLs,
and a valid Pass 1 verification audit block with human review hold.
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
    "/orgs/1563/cold-cases.htm",
}

CLEARINGHOUSE_DOMAINS = {
    "charleyproject.org",
    "www.charleyproject.org",
    "ncmissingpersons.org",
    "www.ncmissingpersons.org",
    "doenetwork.org",
    "www.doenetwork.org",
}

KNOWN_NEWS_DOMAINS = {
    "wbbjtv.com",
    "www.wbbjtv.com",
    "radionwtn.com",
    "www.radionwtn.com",
    "timesnews.net",
    "www.timesnews.net",
    "johnsoncitypress.com",
    "www.johnsoncitypress.com",
    "wate.com",
    "www.wate.com",
    "wbir.com",
    "www.wbir.com",
    "wkrn.com",
    "www.wkrn.com",
    "newschannel5.com",
    "www.newschannel5.com",
    "thunderboltradio.com",
    "www.thunderboltradio.com",
    "3bmedianews.com",
    "www.3bmedianews.com",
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

    # Allow specific known central registries
    if parsed.path in ALLOWED_CENTRAL_REGISTRY_PATHS:
        return False, ""

    # Bare domain / root path with no query parameters
    if (not path or path in ("", "/")) and not query:
        return True, f"bare domain / generic root homepage URL: {url}"

    return False, ""


def is_pass1_file(text: str) -> bool:
    """Determine if a file represents a Pass 1 research record."""
    # Match files with Pass 1 complete working status (and not Pass 2 complete or Pass 0)
    if re.search(r"^-\s+(?:\*\*)?Working status:(?:\*\*)?\s*.*Pass 1.*complete", text, re.M | re.I):
        if "Pass 2 complete" not in text and "Pass 2" not in text.split("## Registry snapshot")[0]:
            return True
    return False


def validate_pass1_file(path: Path) -> list[str]:
    """Validate a single Pass 1 file and return list of validation errors."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines:
        return ["File is empty"]

    if not is_pass1_file(text):
        return []

    errors: list[str] = []

    # 1. Candidate ID
    if not re.search(r"^-\s+(?:\*\*)?Candidate ID:(?:\*\*)?\s*`?CAND\d+`?", text, re.M | re.I):
        errors.append("Missing or invalid 'Candidate ID: CAND####'")

    # 2. Working status with awaiting human review
    ws_match = re.search(r"^-\s+(?:\*\*)?Working status:(?:\*\*)?\s*(.*)$", text, re.M | re.I)
    if not ws_match:
        errors.append("Missing 'Working status' header field")
    else:
        ws_val = ws_match.group(1).casefold()
        if "awaiting human review" not in ws_val:
            errors.append("Working status must contain 'awaiting human review'")

    # 3. Last verified date
    if not re.search(r"^-\s+(?:\*\*)?Last verified:(?:\*\*)?", text, re.M | re.I):
        errors.append("Missing 'Last verified' date metadata")

    # 4. Registry snapshot
    if not re.search(r"^##\s+Registry snapshot", text, re.M | re.I):
        errors.append("Missing '## Registry snapshot' section")

    # 5. Physical profile
    if not re.search(r"^##\s+Physical and descriptive profile", text, re.M | re.I):
        errors.append("Missing '## Physical and descriptive profile' section")

    # 6. Primary source log section
    if not re.search(r"^##\s+Primary source log", text, re.M | re.I):
        errors.append("Missing '## Primary source log' section")

    # 7. Minimal sourced chronology
    if not re.search(r"^##\s+Minimal sourced chronology", text, re.M | re.I):
        errors.append("Missing '## Minimal sourced chronology' section")

    # 8. Date semantics and source conflict analysis
    if not re.search(r"^##\s+(?:Date semantics and source conflict analysis|Discrepancies|Source conflict)", text, re.M | re.I):
        errors.append("Missing '## Date semantics and source conflict analysis' section")

    # 9. Primary-source coverage gaps
    if not re.search(r"^##\s+(?:Primary-source coverage gaps|Primary coverage gaps)", text, re.M | re.I):
        errors.append("Missing '## Primary-source coverage gaps' section")

    # 10. Research observations
    if not re.search(r"^##\s+Research observations", text, re.M | re.I):
        errors.append("Missing '## Research observations' section")

    # 11. Escalation review
    if not re.search(r"^##\s+Escalation review", text, re.M | re.I):
        errors.append("Missing '## Escalation review' section")

    # 12. Privacy review
    if not re.search(r"^##\s+Privacy review", text, re.M | re.I):
        errors.append("Missing '## Privacy review' section")

    # 13. Promotion checkpoint
    if not re.search(r"^##\s+Promotion checkpoint", text, re.M | re.I):
        errors.append("Missing '## Promotion checkpoint' section")
    else:
        # Check human review boxes are unchecked
        if re.search(r"^-\s+\[x\]\s+Human review complete", text, re.M | re.I):
            errors.append("Promotion checkpoint: 'Human review complete' must remain unchecked ('[ ]') until independent human review")
        if re.search(r"^-\s+\[x\]\s+Ready for formal CASE assignment", text, re.M | re.I):
            errors.append("Promotion checkpoint: 'Ready for formal CASE assignment' must remain unchecked ('[ ]') until human sign-off")

    # 14. Pass 1 verification audit
    audit_match = re.search(r"^##\s+Pass 1 verification audit\s*\n(.*)$", text, re.M | re.I | re.S)
    if not audit_match:
        errors.append("Missing '## Pass 1 verification audit' section")
    else:
        audit_text = audit_match.group(1)

        # Audit result: PASS or PASS WITH ...
        if not re.search(
            r"^-\s+(?:\*\*)?(?:Audit result|Verification result|Pass 1 audit result):(?:\*\*)?\s*`?PASS(?:\s+WITH\s+[A-Z0-9\s/_-]+)?`?",
            audit_text,
            re.M | re.I,
        ):
            errors.append("Audit block: Missing or invalid 'Audit result: PASS'")

        # Sources reopened
        if not re.search(r"^-\s+(?:\*\*)?Sources reopened:(?:\*\*)?", audit_text, re.M | re.I):
            errors.append("Audit block: Missing '- **Sources reopened:**'")

        # Corrections made
        if not re.search(r"^-\s+(?:\*\*)?(?:Corrections made|Verified items):(?:\*\*)?", audit_text, re.M | re.I):
            errors.append("Audit block: Missing '- **Corrections made:**'")

        # Unresolved conflicts
        if not re.search(r"^-\s+(?:\*\*)?Unresolved conflicts:(?:\*\*)?", audit_text, re.M | re.I):
            errors.append("Audit block: Missing '- **Unresolved conflicts:**'")

        # Primary gaps
        if not re.search(r"^-\s+(?:\*\*)?(?:Primary gaps|Primary-source gaps):(?:\*\*)?", audit_text, re.M | re.I):
            errors.append("Audit block: Missing '- **Primary gaps:**'")

        # Publication/promotion gate
        gate_match = re.search(r"^-\s+(?:\*\*)?(?:Publication/promotion gate|Publication gate|Promotion gate):(?:\*\*)?\s*(.*)$", audit_text, re.M | re.I)
        if not gate_match:
            errors.append("Audit block: Missing '- **Publication/promotion gate:**'")
        elif "awaiting human review" not in gate_match.group(1).casefold():
            errors.append("Audit block: Publication/promotion gate must state 'Awaiting human review'")

    # 15. Source Taxonomy & URL Validation
    primary_log_match = re.search(r"^##\s+Primary source log\s*\n(.*?)(?=^##\s+|\Z)", text, re.M | re.S)
    if primary_log_match:
        primary_log = primary_log_match.group(1)
        src_blocks = re.findall(r"(###\s+SRC\d+.*?\n(?=(?:###\s+SRC\d+|\Z)))", primary_log, re.S)
        for sb in src_blocks:
            src_id_match = re.search(r"###\s+(SRC\d+)", sb)
            src_id = src_id_match.group(1) if src_id_match else "SRC????"

            # Extract fields
            publisher_match = re.search(r"^-\s+(?:\*\*)?Publisher:(?:\*\*)?\s*(.*)$", sb, re.M | re.I)
            source_type_match = re.search(r"^-\s+(?:\*\*)?Source type:(?:\*\*)?\s*(.*)$", sb, re.M | re.I)
            url_match = re.search(r"^-\s+(?:\*\*)?(?:URL|Exact URL):(?:\*\*)?\s*(\S+)", sb, re.M | re.I)

            publisher = publisher_match.group(1).strip() if publisher_match else ""
            source_type = source_type_match.group(1).strip() if source_type_match else ""
            url = url_match.group(1).strip() if url_match else ""

            # Check clearinghouses in primary log
            if url:
                parsed_u = urlparse(url)
                u_domain = parsed_u.netloc.lower()
                if u_domain in CLEARINGHOUSE_DOMAINS:
                    errors.append(f"{src_id}: Clearinghouse URL ({url}) must be in secondary/archival log, not Primary source log")
                if u_domain in KNOWN_NEWS_DOMAINS:
                    errors.append(f"{src_id}: News outlet URL ({url}) must be in secondary source log, not Primary source log")

            # Check publisher & source_type against news keywords
            for kw in ["wbbj", "wate", "wbir", "wkrn", "wtvf", "radio nwtn", "times news", "johnson city press", "thunderbolt"]:
                if kw in publisher.casefold():
                    errors.append(f"{src_id}: News publisher '{publisher}' cannot be in Primary source log")
                    break

            for cl in ["charley project", "cue center", "doe network"]:
                if cl in publisher.casefold():
                    errors.append(f"{src_id}: Clearinghouse '{publisher}' cannot be in Primary source log")
                    break

    # Validate all URLs across all source logs
    all_source_urls = re.findall(r"^-\s+(?:\*\*)?(?:URL|Exact URL):(?:\*\*)?\s*(\S+)", text, re.M | re.I)
    for u in all_source_urls:
        cleaned_u = u.strip().strip("<>\"'").strip()
        is_gen, gen_reason = is_generic_url(cleaned_u)
        if is_gen:
            errors.append(f"Generic/invalid URL found: {cleaned_u} ({gen_reason})")

    return errors


def check_all_pass1_files(root: Path = ROOT) -> dict[Path, list[str]]:
    """Scan all candidate files and return a dict of {path: [errors]} for failing Pass 1 files."""
    in_prog = root / "research" / "in-progress"
    if not in_prog.exists():
        return {}

    failures: dict[Path, list[str]] = {}
    for path in sorted(in_prog.glob("CAND*.md")):
        file_errors = validate_pass1_file(path)
        if file_errors:
            failures[path] = file_errors

    return failures


def assert_pass1_verified(root: Path = ROOT) -> None:
    """Raise SystemExit if any Pass 1 files fail validation."""
    failures = check_all_pass1_files(root)
    if not failures:
        return

    details = []
    for path, errors in sorted(failures.items()):
        rel_path = path.relative_to(root)
        err_list = "\n    - ".join(errors)
        details.append(f"  - {rel_path}:\n    - {err_list}")

    formatted_details = "\n".join(details)
    raise SystemExit(
        "Trace-TN Pass 1 verification gate failed: one or more Pass 1 files have structural or verification errors.\n"
        f"{formatted_details}\n"
        "See PROTOCOL.md and AGENTS.md for requirements and correct all issues before proceeding."
    )


def main() -> None:
    in_prog = ROOT / "research" / "in-progress"
    if not in_prog.exists():
        print("No research/in-progress directory found.")
        sys.exit(0)

    total_scanned = 0
    failures = check_all_pass1_files(ROOT)

    for path in sorted(in_prog.glob("CAND*.md")):
        text = path.read_text(encoding="utf-8")
        if is_pass1_file(text):
            total_scanned += 1

    if failures:
        print(f"Pass 1 verification gate: FAILED ({len(failures)} failed files out of {total_scanned} scanned)")
        for path, errors in sorted(failures.items()):
            print(f"  - {path.relative_to(ROOT)}:")
            for err in errors:
                print(f"      * {err}")
        sys.exit(1)
    else:
        print(f"Pass 1 verification gate: clear ({total_scanned} Pass 1 files verified).")


if __name__ == "__main__":
    main()
