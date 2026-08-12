# Trace-TN

**An open evidence project for Tennessee missing persons.**

Trace-TN is a research project for collecting, organizing, and comparing publicly available information about missing-person cases connected to Tennessee.

The goal is not to conduct amateur criminal investigations. The goal is to make the public record easier to understand: preserve provenance, build careful timelines, identify conflicting or changing information, and surface gaps that deserve further source-based research.

## Current status

Trace-TN has completed its initial three-case methodology pilot:

- CASE0001 — Layla Santanello
- CASE0002 — Jennifer Wix
- CASE0003 — Daniel James Dewey

All three are currently marked **Complete for now** for Trace-TN research purposes. That label describes the current research pass, not the status of the underlying missing-person investigation.

The methodology is now intentionally stable unless a later case exposes a genuinely new evidence, safety, or reproducibility problem.

## Public website

The reader-facing static site lives in [`docs/`](docs/) and uses Bootstrap 5.3.8 with a small project-specific stylesheet.

The public site is intentionally separate from the research files. Case pages are curated public renderings rather than verbatim copies of working research notes.

To publish with GitHub Pages using branch publishing:

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch **`main`** and folder **`/docs`**.
4. Save.

No build step, package manager, or GitHub Actions workflow is required for the current site.

## Core principles

- **Evidence first.** Factual claims must be traceable to an identified source.
- **Preserve disagreement.** Conflicting source claims are recorded rather than silently resolved.
- **Separate fact from analysis.** Research observations and automated suggestions are not treated as established facts.
- **Protect people.** Trace-TN does not publish suspect lists, accusations, doxxing, private records, or unnecessary sensitive information.
- **Human review matters.** AI and automation may assist research, but they do not establish investigative facts.
- **Stay small until it works.** The project adds structure and automation only when the research demonstrates a need for them.

## v0.1 scope

The initial pilot is limited to publicly documented missing adults with a Tennessee nexus. Juvenile cases are intentionally out of scope while the project's privacy and evidence practices are being tested.

An in-scope adult case may make limited reference to a minor when necessary to accurately document the adult case, but Trace-TN does not create a separate juvenile case record in v0.1.

See [PROTOCOL.md](PROTOCOL.md) for the research rules and [ETHICS.md](ETHICS.md) for the project's safety and privacy boundaries.

## What Trace-TN is not

Trace-TN is not a law-enforcement agency, a tip line, a crowdsourced accusation platform, or a substitute for official missing-person systems.

Information that may materially help locate a missing person should be provided to the appropriate investigating agency or official tip channel.

## Development approach

The research record remains the source of truth. The website is a public reading layer for reviewed material.

Keep both sides simple until actual use demonstrates a need for additional data structures, automation, navigation, or tooling.
