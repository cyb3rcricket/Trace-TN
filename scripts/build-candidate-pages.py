#!/usr/bin/env python3
"""Build Trace-TN's public research queue and internal Markdown dashboard.

Source of truth:
    data/candidates.csv

Outputs:
    docs/research-queue.html
    RESEARCH-QUEUE.md

The public page includes only candidates whose `publication_disposition` is
`full_record` or `listing_only` (set by the Dec 26, 2026 adjudicated research
program; see the disposition table) and that are not already represented by a
Trace-TN CASE file. Public cards do not expose internal scores or tiers.
"""

from __future__ import annotations

import csv
import html
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "data" / "candidates.csv"
PUBLIC_OUT = ROOT / "docs" / "research-queue.html"
DASHBOARD_OUT = ROOT / "RESEARCH-QUEUE.md"

PUBLIC_DISPOSITIONS = {"full_record", "listing_only"}


def load_rows():
    with CANDIDATES.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def format_date(value: str) -> str:
    value = (value or "").strip()
    if not value:
        return "Date not yet normalized"
    try:
        dt = datetime.strptime(value, "%Y-%m-%d")
        return f"{dt.strftime('%B')} {dt.day}, {dt.year}"
    except ValueError:
        return value


def format_location(row) -> str:
    city = (row.get("city") or "").strip()
    county = (row.get("county") or "").strip()
    county_label = county if "county" in county.lower() else (f"{county} County" if county else "")

    if city and county_label:
        if city.casefold() == county_label.casefold():
            return city
        return f"{city} · {county_label}"
    return city or county_label or "Tennessee location not yet normalized"


def public_rows(rows):
    selected = [
        row for row in rows
        if (row.get("publication_disposition") or "").strip() in PUBLIC_DISPOSITIONS
        and not (row.get("existing_trace_tn_case") or "").strip()
    ]
    return sorted(selected, key=lambda row: row.get("name", "").casefold())


def build_public_html(rows):
    selected = public_rows(rows)
    count = len(selected)
    card_blocks = []
    for row in selected:
        name = html.escape((row.get("name") or "").strip())
        location = html.escape(format_location(row))
        date_str = html.escape(format_date(row.get("missing_date", "")))
        is_listing = (row.get("publication_disposition") or "").strip() == "listing_only"
        pill_cls = "status-listing" if is_listing else "status-queued"
        pill_label = "Official listing" if is_listing else "Research queued"
        note_text = (
            "Published from the official listing only. More information is added as it is verified."
            if is_listing
            else "Full source-by-source review is pending. More information is coming soon."
        )
        card_blocks.append(
            f"""        <div class="col-md-6 col-xl-4">
          <article class="queue-card">
            <div><span class="status-pill {pill_cls}">{pill_label}</span></div>
            <h2>{name}</h2>
            <p class="text-secondary">{location}<br>Missing/date noted: {date_str}</p>
            <p class="queue-restraint-note">{note_text}</p>
          </article>
        </div>"""
        )

    cards_html = "\n\n".join(card_blocks)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Trace-TN research queue: Tennessee missing-person cases identified for future source-by-source evidence review.">
  <title>Research Queue — Trace-TN</title>
  <link rel="stylesheet" href="assets/site.css?v=20261227">
</head>
<body class="page-queue" id="top">
<a class="skip-link" href="#queueCards">Skip to official-listing queue</a>

<div class="lc-wrapper">
  <div class="lc-top-cap" aria-hidden="true"></div>

  <header class="lc-header">
    <a class="lc-logo" href="index.html">
      <span class="lc-logo-strong">Trace</span><span class="lc-logo-light">TN</span>
    </a>
    <div class="lc-header-meta">
      <div>official-listing queue: <strong>{count} cases queued</strong></div>
      <div>scope rule: <strong>registry-level information only</strong></div>
    </div>
  </header>

  <div class="lc-sheet">
    <nav class="navbar" aria-label="Primary">
      <ul class="navbar-nav">
        <li><a class="nav-link" href="index.html">Reviewed Cases</a></li>
        <li><a class="nav-link active" aria-current="page" href="research-queue.html">Research Queue</a></li>
        <li><a class="nav-link" href="methodology.html">Methodology &amp; Ethics</a></li>
      </ul>
      <span class="lc-nav-badge">{count} OFFICIAL LISTINGS</span>
    </nav>

    <header class="queue-header">
      <div class="site-kicker">Preliminary Public Index &nbsp;/&nbsp; Official-Listing Depth Only</div>
      <h1>Research queue</h1>
      <p class="lead mb-2">These {count} Tennessee missing-person cases have been identified through preliminary source triage as potentially suitable for a future Trace-TN evidence pass.</p>
      <p class="small text-secondary mb-0">A listing here is <strong>not</strong> a completed case investigation, endorsement of every intake claim, or ranking of the importance of one missing person over another. Full source-by-source review is still pending.</p>
    </header>

    <div class="public-gap p-4 mt-3">
      <strong>Why these placeholders are limited:</strong> Trace-TN does not turn discovery notes into established facts, and current minors do not receive full narrative dossiers under Trace-TN v0.1 scope rules. Each card below reproduces only name, jurisdiction, and missing date from an active official listing.
    </div>

    <main>
      <div class="row queue-grid" id="queueCards">
{cards_html}
      </div>
    </main>
  </div>

  <footer class="lc-footer-bar">
    <span>Trace-TN &nbsp;/&nbsp; Preliminary Official-Listing Queue ({count} Entries)</span>
    <span class="lc-footer-logo"><strong>Trace</strong><span>TN</span></span>
  </footer>
</div>

<div class="lc-colophon">
  <div>
    <a href="index.html">Reviewed Cases</a> ·
    <a href="methodology.html">Methodology &amp; Ethics</a> ·
    <a href="#top">Scroll to Top</a>
  </div>
  <div>Open Evidence Archive · Public-Interest Research</div>
</div>
</body>
</html>
"""


def build_dashboard(rows):
    counts = {}
    for row in rows:
        tier = row.get("research_priority_tier") or "unscored"
        counts[tier] = counts.get(tier, 0) + 1

    lines = [
        "# Trace-TN Research Queue",
        "",
        "Generated from [`data/candidates.csv`](data/candidates.csv). The CSV is the source of truth.",
        "",
        "This file is an internal research-planning view. Priority scores measure researchability, source quality, verification potential, project fit, and Trace-TN's ability to add useful organization. They do **not** rank the importance of missing people.",
        "",
        "Public placeholders are generated only for `strong` and `good` candidates that are not already represented by a completed Trace-TN CASE file.",
        "",
        "## Summary",
        "",
        f"- Strong: **{counts.get('strong', 0)}**",
        f"- Good: **{counts.get('good', 0)}**",
        f"- Verify first: **{counts.get('verify_first', 0)}**",
        f"- Low priority / gated: **{counts.get('low_priority', 0)}**",
        "",
    ]

    labels = [
        ("strong", "Strong"),
        ("good", "Good"),
        ("verify_first", "Verify first"),
        ("low_priority", "Low priority / gated"),
    ]

    for tier, label in labels:
        section = [row for row in rows if row.get("research_priority_tier") == tier]
        section.sort(
            key=lambda row: (
                -int(row.get("research_priority_score") or 0),
                row.get("name", "").casefold(),
            )
        )
        lines.extend([
            f"## {label} — {len(section)}",
            "",
            "| Candidate | Name | Score | Registry status | Existing case | Reason |",
            "|---|---|---:|---|---|---|",
        ])
        for row in section:
            reason = (row.get("research_priority_reason") or "").replace("|", "\\|").strip()
            existing = (row.get("existing_trace_tn_case") or "").strip() or "—"
            name = (row.get("name") or "").replace("|", "\\|")
            lines.append(
                f"| {row.get('candidate_id','')} | {name} | {row.get('research_priority_score','')} | "
                f"{row.get('candidate_status','')} | {existing} | {reason} |"
            )
        lines.append("")

    lines.extend([
        "## Regeneration",
        "",
        "From the repository root:",
        "",
        "```bash",
        "python3 scripts/build-candidate-pages.py",
        "```",
        "",
        "Do not hand-edit this dashboard or `docs/research-queue.html`; update `data/candidates.csv` and regenerate.",
        "",
    ])
    return "\n".join(lines)


def main():
    rows = load_rows()
    PUBLIC_OUT.write_text(build_public_html(rows), encoding="utf-8")
    DASHBOARD_OUT.write_text(build_dashboard(rows), encoding="utf-8")
    print(f"Wrote {PUBLIC_OUT.relative_to(ROOT)} with {len(public_rows(rows))} queued cases")
    print(f"Wrote {DASHBOARD_OUT.relative_to(ROOT)} with {len(rows)} registry candidates")


if __name__ == "__main__":
    main()
