# Trace-TN

**An open evidence project for Tennessee missing persons.**

Trace-TN is a research project for collecting, organizing, and comparing publicly available information about missing-person cases connected to Tennessee.

The goal is not to conduct amateur criminal investigations. The goal is to make the public record easier to understand: preserve provenance, build careful timelines, identify conflicting or changing information, surface gaps that deserve further source-based research, and organize fragmented evidence well enough that overlooked source-backed connections can become visible.

## Current status

Trace-TN currently has 64 reviewed case records:

- CASE0001 — Layla Santanello — **Complete for now**
- CASE0002 — Jennifer Wix — **Complete for now**
- CASE0003 — Daniel James Dewey — **Complete for now**
- CASE0004 — Bethany Leanne Markowski — **Complete for now**
- CASE0005 — Tabitha Danielle Tuders — **Complete for now**
- CASE0006–CASE0064 — 59 additional case records — **Complete for now**

**Complete for now** describes the current Trace-TN research pass, not the status of the underlying missing-person investigation. A case can be reopened when a material new primary source, authoritative update, or previously inaccessible archival record becomes available.

CASE0004 and CASE0005 are historical juvenile-at-disappearance cases. The scope allows these cases only when the missing person would now be an adult and remains publicly listed as missing by an official source. Current minors do not receive case records; where an official listing exists, a current minor appears only as a listing-only placeholder on the public research queue page, with no research file and no dossier.

CASE0005 is also the first case to receive an external deep-research red-team pass before human review. External systems were used only for read-only source discovery; Trace-TN independently checked findings before incorporation. The red-team pass improved source depth but did not produce an escalation-worthy finding.

In December 2026, Trace-TN researched the full 122-candidate registry. 59 candidates with verified official records were promoted to CASE0006–CASE0064. The remaining candidates are held (no verified official record, or a still-minor gate), confirmed resolved and not published as missing, or already represented by an earlier CASE record. Each candidate's outcome is recorded in the `publication_disposition` column of the candidate registry.

The methodology remains intentionally stable unless a later case exposes a genuinely new evidence, safety, or reproducibility problem.

## Candidate registry and research queue

Trace-TN maintains a structured intake and triage layer separately from completed CASE files.

- [`data/candidates.csv`](data/candidates.csv) — source-of-truth candidate registry, including intake provenance, status uncertainty, internal research-priority triage, and each candidate's publication disposition.
- [`RESEARCH-QUEUE.md`](RESEARCH-QUEUE.md) — generated human-readable GitHub dashboard of the full candidate registry.
- [`research/in-progress/`](research/in-progress/) — private working research files for candidates that passed promotion preflight but are not yet completed CASE records.
- [`research/escalations/`](research/escalations/) — private records for potentially material source-backed connections that require special verification or possible agency referral before publication continues.
- [`scripts/build-candidate-pages.py`](scripts/build-candidate-pages.py) — dependency-free generator used by the public-build wrapper.
- [`scripts/check_escalation_holds.py`](scripts/check_escalation_holds.py) — publication-safety check that fails when an escalation disclosure hold is active.
- [`scripts/build-public.py`](scripts/build-public.py) — canonical public regeneration command; checks escalation holds before writing generated public output.
- [`docs/research-queue.html`](docs/research-queue.html) — public placeholder index for candidates published from official listings only (currently 18), selected by the registry's `publication_disposition` column rather than by triage tier.

The internal research-priority score measures researchability, source quality, verification potential, project fit, and Trace-TN's ability to add useful organization. It is **not** a ranking of the importance of missing people and is not displayed on the public site.

Public research-queue entries are intentionally limited. They are preliminary placeholders, not completed case records, and they do not automatically promote a candidate into a CASE file.

To regenerate public queue output after changing `data/candidates.csv`:

```bash
python3 scripts/build-public.py
```

Do not hand-edit `RESEARCH-QUEUE.md` or `docs/research-queue.html`; update the CSV and regenerate. `build-public.py` stops before writing output if an active escalation disclosure hold exists.

## Escalation workflow

Trace-TN may occasionally surface a concrete source-backed connection that appears materially new or potentially useful to an investigating agency. That does **not** authorize open-ended investigation.

When a possible escalation trigger appears, normal expansion and publication stop. The observation is recorded privately, independently rechecked, reviewed by a human, and referred to the appropriate official channel only when warranted. Suspect theories, private-person research, rumors, vague similarities, and AI-generated suggestions do not qualify by themselves.

See [`ESCALATION.md`](ESCALATION.md) for trigger criteria, status values, the significance test, disclosure-hold rules, and agency-referral boundaries. Escalation records remain under `research/escalations/` and are excluded from the public site.

## Public website

The reader-facing static site lives in [`docs/`](docs/) and uses Bootstrap 5.3.8 with a small project-specific stylesheet.

The public site is intentionally separate from the research files. CASE0001–CASE0005 are hand-curated public renderings of their research records. CASE0006 onward are complete-record pages rendered from the full CASE dossiers in the same site shell — identification, source logs, chronology, discrepancies, gaps, and observations, without the dossier's internal working notes. A completed research record does not need to be published until it has been separately reviewed for responsible public presentation.

The public research queue is a separate preliminary layer. It exposes only basic registry-level information and clearly states that full source review is pending.

To publish with GitHub Pages using branch publishing:

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch **`main`** and folder **`/docs`**.
4. Save.

No package manager or GitHub Actions workflow is required for the current site. Before public regeneration or case publication work, run `python3 scripts/check_escalation_holds.py`; use `python3 scripts/build-public.py` for generated public queue output.

## Core principles

- **Evidence first.** Factual claims must be traceable to an identified source.
- **Preserve disagreement.** Conflicting source claims are recorded rather than silently resolved.
- **Separate fact from analysis.** Research observations and automated suggestions are not treated as established facts.
- **Protect people.** Trace-TN does not publish suspect lists, accusations, doxxing, private records, or unnecessary sensitive information.
- **Human review matters.** AI and automation may assist research, but they do not establish investigative facts.
- **Escalate carefully.** Potentially material new connections trigger verification and a publication hold, not broader amateur investigation.
- **Stay small until it works.** The project adds structure and automation only when the research demonstrates a need for them.

## v0.1 scope

The initial pilot focused on publicly documented missing adults with a Tennessee nexus. Trace-TN may also include a historical juvenile-at-disappearance case when the person would now be an adult and remains publicly listed as missing by an official law-enforcement source, NCMEC, NamUs, or a comparable official repository.

People who are still minors at the time of Trace-TN research do not receive case records. Where an official listing exists, they appear only as listing-only placeholders on the public research queue. Historical juvenile-at-disappearance cases receive additional privacy restraint: collect and republish only information materially necessary to document the disappearance, current status, public appeals, discrepancies, and source provenance.

An in-scope adult case may make limited reference to a minor when necessary to accurately document the adult case, but information about the minor must be limited to what is necessary to understand the adult case.

See [PROTOCOL.md](PROTOCOL.md) for the research rules, [ETHICS.md](ETHICS.md) for the project's safety and privacy boundaries, and [ESCALATION.md](ESCALATION.md) for potentially actionable source-backed connections.

## What Trace-TN is not

Trace-TN is not a law-enforcement agency, a tip line, a crowdsourced accusation platform, or a substitute for official missing-person systems.

Information that may materially help locate a missing person should be provided to the appropriate investigating agency or official tip channel. Trace-TN's escalation workflow exists to verify and route potentially useful public-source observations responsibly, not to pursue them independently.

## Development approach

The research record remains the source of truth. The website is a public reading layer for reviewed material plus a clearly separated preliminary research queue.

Keep both sides simple until actual use demonstrates a need for additional data structures, automation, navigation, or tooling.
