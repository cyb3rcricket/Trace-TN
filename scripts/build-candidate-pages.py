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
import json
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
    public_data = [
        {
            "name": (row.get("name") or "").strip(),
            "location": format_location(row),
            "date": format_date(row.get("missing_date", "")),
            "listing": (row.get("publication_disposition") or "").strip() == "listing_only",
        }
        for row in selected
    ]
    queue_json = json.dumps(public_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    count = len(selected)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Trace-TN research queue: Tennessee missing-person cases identified for future source-by-source evidence review.">
  <title>Research Queue — Trace-TN</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
  <link rel="stylesheet" href="assets/site.css">
</head>
<body>
<nav class="navbar navbar-expand-lg bg-white border-bottom">
  <div class="container py-2">
    <a class="navbar-brand" href="index.html">Trace-TN</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation"><span class="navbar-toggler-icon"></span></button>
    <div class="collapse navbar-collapse" id="mainNav"><ul class="navbar-nav ms-auto">
      <li class="nav-item"><a class="nav-link" href="index.html#cases">Reviewed cases</a></li>
      <li class="nav-item"><a class="nav-link active" aria-current="page" href="research-queue.html">Research queue</a></li>
      <li class="nav-item"><a class="nav-link" href="methodology.html">Methodology &amp; ethics</a></li>
    </ul></div>
  </div>
</nav>

<header class="hero py-5"><div class="container py-4">
  <div class="site-kicker mb-3">Preliminary public index</div>
  <h1 class="display-5 fw-bold mb-3">Research queue</h1>
  <p class="lead lead-narrow text-secondary mb-3">These {count} Tennessee missing-person cases have been identified through preliminary source triage as potentially suitable for a future Trace-TN evidence pass.</p>
  <p class="lead-narrow mb-0">A listing here is <strong>not</strong> a completed case investigation, endorsement of every intake claim, or ranking of the importance of one missing person over another. Full source-by-source review is still pending.</p>
</div></header>

<main><section class="py-5"><div class="container">
  <div class="d-flex flex-column flex-lg-row justify-content-between align-items-lg-end gap-3 mb-4">
    <div><div class="site-kicker mb-2">Coming research</div><h2 class="h1 mb-1">{count} cases queued</h2>
    <p class="text-secondary mb-0">Public placeholders use only basic registry-level information. Internal triage scores and tiers remain in GitHub.</p></div>
    <a class="btn btn-outline-secondary" href="index.html#cases">View reviewed cases</a>
  </div>
  <div class="public-gap rounded-3 p-4 mb-4"><strong>Why these placeholders are limited:</strong> Trace-TN does not turn discovery notes into established facts. Each case will receive a separate evidence review before a full public case record is published.</div>
  <div class="row g-4" id="queueCards"></div>
  <noscript><p class="alert alert-secondary mt-4">JavaScript is required to render the preliminary queue cards on this page.</p></noscript>
</div></section></main>

<footer class="py-4 mt-5"><div class="container small d-flex flex-column flex-md-row justify-content-between gap-2">
  <span>Trace-TN · Evidence-first public research</span><div class="d-flex gap-3"><a href="index.html">Home</a><a href="methodology.html">Methodology &amp; ethics</a></div>
</div></footer>

<script>
const queueCases={queue_json};
const cards=document.getElementById("queueCards");
for(const item of queueCases){{
  const col=document.createElement("div");
  col.className="col-md-6 col-xl-4";
  const article=document.createElement("article");
  article.className="card case-card shadow-sm";
  const body=document.createElement("div");
  body.className="card-body p-4";
  const pill=document.createElement("span");
  pill.className="status-pill status-queued mb-3";
  pill.textContent=item.listing?"Official listing":"Research queued";
  if(item.listing){{pill.classList.remove("status-queued");pill.classList.add("status-listing");}}
  const title=document.createElement("h2");
  title.className="h4";
  title.textContent=item.name;
  const meta=document.createElement("p");
  meta.className="text-secondary";
  meta.append(document.createTextNode(item.location),document.createElement("br"),document.createTextNode("Missing/date noted: "+item.date));
  const note=document.createElement("p");
  note.className="mb-0";
  note.textContent=item.listing?"Published from the official listing only. More information is added as it is verified.":"Full source-by-source review is pending. More information is coming soon.";
  body.append(pill,title,meta,note);
  article.append(body);
  col.append(article);
  cards.append(col);
}}
</script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>
</body></html>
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
