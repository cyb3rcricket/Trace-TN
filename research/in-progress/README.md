# In-progress research

This directory is Trace-TN's private working layer for candidates that have passed promotion preflight but have **not** yet become completed CASE records.

Files here are intentionally keyed to `CAND` IDs. A candidate keeps its candidate identity while research is incomplete; a formal `CASE####` ID is assigned only when the project deliberately promotes the research into the case workflow.

## Current working set

- CAND0015 — Kevin Darryl Greene
- CAND0065 — Linda Carol Taylor
- CAND0007 — Eva Alejandra Lopez

CAND0107 — Tabitha Danielle Tuders was human-reviewed and promoted to `CASE0005` on August 22, 2026. Its former working file remains available through Git history; the completed case record is now the maintained research record.

## Rules for this directory

- Working notes are provisional and may contain unresolved source conflicts.
- Every factual claim should be tied to a source before it moves into a completed CASE file.
- Preserve conflicting source claims instead of silently choosing one.
- Do not add suspects, theories, accusations, private-person investigation, or unnecessary sensitive details.
- Keep official/primary-source verification separate from secondary reporting.
- Do not treat a working file as publication-ready.
- Every working file must receive an `## Escalation review` checkpoint before human review is completed. Default to `Escalation status: none` unless a concrete trigger in `ESCALATION.md` is present.
- If an escalation trigger appears, stop normal expansion, set `Public disclosure hold: yes`, create a record under `research/escalations/`, and follow `ESCALATION.md` before publication resumes.
- When a candidate is formally promoted, create the next `CASE####` file from `CASE-TEMPLATE.md`, record the originating candidate ID, preserve the candidate row for provenance, and remove the working file after the completed CASE record has been verified.

A normal no-trigger checkpoint should use this minimal block:

```text
## Escalation review

- Escalation status: none
- Escalation record: none
- Public disclosure hold: no
- Agency referral considered: no
- Outcome / notes: no escalation trigger identified during current research pass
```

This directory and `research/escalations/` are excluded from the public GitHub Pages build.
