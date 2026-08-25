# Agent Instructions

Before changing this repository, read `README.md`, `PROTOCOL.md`, `ETHICS.md`, `ESCALATION.md`, and `RAPID-PREP.md`.

## Priorities

1. Protect research integrity and people affected by the cases.
2. Preserve source provenance and uncertainty.
3. Prefer the smallest change that solves the current problem.
4. Keep the project understandable to a human reviewer.

## Guardrails

- Do not invent facts, sources, citations, dates, identifiers, or case details.
- Do not turn an inference or AI-generated suggestion into an established fact.
- Do not add accusations, suspect lists, private-person dossiers, or invasive personal data.
- Do not silently resolve conflicting source claims.
- Do not create synthetic ranges or average conflicting figures (e.g. heights, weights, dates); preserve source conflicts explicitly.
- Do not cite generic domain names or top-level database homepages as proof of case facts; exact, reproducible case-specific URLs are required (unless a legitimate central official registry actively lists the individual on that page).
- Do not mark a Rapid Prep (Pass 0) candidate as `rapid_prep_complete` or `pass_0_verified` immediately upon drafting; independent adversarial source re-verification (Phase B) and a completed audit block (Phase C) are strictly required per `RAPID-PREP.md`.
- Do not add frameworks, databases, services, dependencies, CI, schemas, or abstraction layers unless the current task actually requires them.
- Do not ingest real case data until the requested workflow and review rules for that data are defined.
- When uncertain, preserve the uncertainty rather than guessing.
- If a concrete source-backed observation may meet an `ESCALATION.md` trigger, stop outward research expansion, keep the material off the public site, and route it into `research/escalations/` for independent verification and human review.
- An escalation is never permission to investigate suspects, relatives, associates, property records, private social accounts, motive, or theories.
- Do not regenerate or publish public output while an escalation disclosure hold is active, or if any Rapid Prep or Pass 1 research file fails verification. Always run `python3 scripts/check_escalation_holds.py`, `python3 scripts/check_rapid_prep.py`, and `python3 scripts/check_pass1.py` before committing research batches; use `python3 scripts/build-public.py` for generated public queue output.

## Working style

Keep changes narrow, readable, and reviewable. Favor plain files and simple scripts over infrastructure. Add complexity only after a concrete research need demonstrates why it is necessary.
