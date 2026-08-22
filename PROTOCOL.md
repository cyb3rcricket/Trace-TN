# Trace-TN Protocol

## Purpose

Trace-TN is an evidence-first research project for organizing and comparing publicly available information about missing people with a Tennessee nexus.

The project records what sources say, preserves conflicting information, and highlights gaps or discrepancies for human review. It may also surface concrete source-backed connections that deserve special verification. It does not determine guilt, identify suspects, or replace law-enforcement investigations.

## v0.1 Scope

Trace-TN v0.1 is intentionally narrow.

A case may be included when:

- the missing person was 18 or older at the relevant time; or, for a historical juvenile-at-disappearance case, the person would be 18 or older today and remains publicly listed as missing by an official law-enforcement source, NCMEC, NamUs, or a comparable official repository;
- the case has a documented Tennessee connection; and
- at least one identifiable public source establishes that the person was reported missing.

People who are still minors at the time of Trace-TN research remain out of scope for v0.1.

Historical juvenile-at-disappearance cases require additional restraint. Collect and republish only information materially necessary to document identity, disappearance chronology, investigative status, official public appeals, discrepancies, and source provenance. Avoid unnecessary school, residential, custody, medical, family, witness, or other sensitive detail. Do not profile relatives or other private people merely because they appear in the public record. Official age-progressed images and identifying information published for the purpose of locating the missing person may be referenced when materially relevant.

An in-scope adult case may make limited reference to a minor when that reference is materially necessary to accurately document the adult's disappearance. The minor does not receive a separate case record unless the historical juvenile-at-disappearance rule above applies, and information about the minor must be limited to what is necessary to understand the adult case.

## Evidence Rules

1. Every factual assertion must remain traceable to an identified source.
2. Conflicting claims must be preserved rather than silently reconciled.
3. An omitted detail is not automatically a contradiction.
4. A source can be authoritative without being infallible.
5. Unverified public discussion may help locate a source, but it does not establish a fact.
6. Automated or AI-assisted extraction may generate candidate findings only. Human review is required before a finding is treated as verified.
7. The project must distinguish clearly between sourced facts, unresolved discrepancies, corrections, evolving investigative understanding, and researcher observations.
8. A gap in Trace-TN's accessible public evidence is not evidence of a gap in the underlying investigation.
9. A court order, civil declaration, or other legal status does not automatically change a law-enforcement missing-person record to located or deceased. Legal/civil status and law-enforcement status must remain separate unless an authoritative source establishes otherwise.
10. Court records may establish that a filing, order, judgment, or legal proceeding exists. Allegations contained in complaints, petitions, motions, affidavits, or other filings remain attributed allegations unless independently established by stronger evidence.

## Potentially Material Connections and Escalation

Trace-TN may notice a concrete connection while organizing public evidence. A potentially useful connection is still only a research observation until independently reviewed.

When an observation meets the trigger criteria in `ESCALATION.md`, normal expansion and publication stop. A `review_required` escalation record must be created under `research/escalations/`, and the material defaults to a public-disclosure hold.

During escalation review:

- do not broaden research into suspects, relatives, associates, property records, private social accounts, or theory building;
- restate the observation neutrally and identify the exact supporting sources;
- separate source-backed facts from Trace-TN inference;
- seek independent verification when reasonably available;
- preserve uncertainty and source conflicts;
- require human review before referral, clearance, or publication resumes;
- use only an appropriate official investigating agency or tip channel if referral is warranted.

An escalation does not mean investigators missed the information, that the observation is correct, or that a person is responsible for anything. It is a controlled verification and routing process.

`review_required`, `referral_recommended`, and `referred` default to `Public disclosure hold: yes`. Public regeneration should not proceed while such a hold is active. The repository's publication-safety check is `python3 scripts/check_escalation_holds.py`; generated public queue output should use `python3 scripts/build-public.py`.

## Minimum Source Capture

For each source used as evidence, record at minimum the URL, publisher, title, publication date when available, retrieval date, and the factual notes relevant to the case. Do not copy entire copyrighted articles into the repository. Preserve only what is needed to identify, verify, and understand the source-backed claim.

## Source Preference

Prefer sources in roughly this order when available:

1. law-enforcement and other government sources;
2. NamUs, NCMEC, and comparable official repositories;
3. established journalism;
4. attributable public statements from family members, attorneys, or organizations;
5. other public material used only as leads to stronger sources.

This ordering is a sourcing preference, not an automatic truth ranking.

Reputable secondary reporting may preserve attributed statements from named officials when no primary publication containing those statements is available. Those claims must remain clearly labeled as secondary evidence and must not be silently promoted to primary-source fact.

## Privacy and Restraint

Trace-TN uses only information that is appropriate to collect and republish for this research purpose. Private accounts, leaked records, data-broker dossiers, doxxing, and unnecessary residential-location precision are out of scope.

The project must not publish accusations, suspect lists, or speculative claims about private individuals.

## Case Status

A case status must be supported by a source. Trace-TN does not mark a person located, deceased, or a case closed based solely on rumor, unauthenticated social-media discussion, an investigator's stated belief about what likely happened, or a civil/legal declaration that does not itself change the law-enforcement case status. Investigative assessment, legal/civil status, and formal law-enforcement status must remain separate.

## Changes to This Protocol

The protocol should evolve only when actual research exposes a need. Avoid adding process, fields, or automation merely because they might be useful later. After the initial pilot refinements, methodology should remain stable unless a later case exposes a genuinely new evidence, safety, or reproducibility problem that the existing rules cannot handle cleanly.
