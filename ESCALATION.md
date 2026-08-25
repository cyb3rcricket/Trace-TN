# Trace-TN Escalation Workflow

Trace-TN is designed to organize fragmented public evidence well enough that overlooked connections can become visible. If research surfaces information that may be materially new and potentially useful to an investigating agency, normal research and publication pause while that information is independently reviewed.

An escalation is a safety and verification workflow. It is **not** permission to investigate suspects, private people, or theories.

## What can trigger escalation

A finding may enter escalation review when public-source research surfaces one or more of the following:

- an authoritative source materially changes or contradicts the accepted last-known time, location, status, or chronology;
- two or more credible sources create a concrete connection between records, locations, identifiers, or cases that does not appear to be documented in the existing Trace-TN record;
- a newly located official record materially changes the known timeline or identifies a previously unlinked official record or agency;
- a source-backed connection appears time-sensitive or plausibly useful to the investigating agency;
- a human reviewer determines that a specific, source-traceable observation deserves verification before publication.

The trigger must be concrete enough to state neutrally and cite. "Interesting," unusual, suspicious, or emotionally compelling is not enough.

## What does not trigger escalation by itself

Do not escalate solely because of:

- theories about who may be responsible;
- rumors, anonymous posts, social-media speculation, or AI-generated suggestions;
- criminal-history, property, relationship, or background research about a private person;
- an already-documented discrepancy that does not add materially new information;
- a vague geographic similarity without a source-backed connection;
- popularity, media attention, or perceived true-crime value.

These items also do not justify expanding research into private people.

## Escalation statuses

Use one of these statuses in an escalation record:

- `review_required` — potentially material information has been identified; normal publication is on hold.
- `verified_non_actionable` — the observation was checked but does not justify referral or further escalation.
- `referral_recommended` — independent verification supports sending a concise evidence packet to the appropriate official agency.
- `referred` — the evidence packet was sent through an appropriate official channel; no further outreach should occur unless requested.
- `cleared_for_publication` — human review determined what, if anything, may safely return to the normal public case record.

A human reviewer must approve transitions out of `review_required`.

## Immediate workflow when a trigger appears

1. **Stop normal expansion.** Do not widen the research into suspects, relatives, associates, private social accounts, property records, or theory building.
2. **Set a public-disclosure hold.** Treat the material as internal while it is reviewed.
3. **Create an escalation record.** Copy `research/escalations/TEMPLATE.md` to the next `ESC####` file and identify the originating `CAND####` and/or `CASE####`.
4. **State the observation neutrally.** Separate what the sources establish from what Trace-TN noticed or inferred.
5. **Independently verify it.** Recheck the underlying sources, seek a second strong source when reasonably available, and preserve conflicts rather than resolving them by assumption.
6. **Run the significance test below.** Human review decides whether the observation is new enough, reliable enough, and potentially useful enough to justify referral.
7. **If warranted, prepare a private evidence packet.** Send it only to the appropriate investigating agency or official tip channel.
8. **Record the outcome.** Note what was reviewed or referred, without publishing sensitive material merely to document the process.
9. **Resume normal publication only after clearance.** A held case does not return to the public workflow until a human reviewer explicitly clears it.

## Significance test

Before recommending referral, the human reviewer should be able to answer yes to all of these:

- **Source-backed:** Is the observation based on identifiable, reviewable evidence?
- **Material:** Could it meaningfully affect the known timeline, location, identity, record linkage, or current search context?
- **Potentially new:** Is there a reasonable basis to think this specific connection is not already explicit in the public record? This does **not** mean assuming law enforcement has missed it.
- **Non-speculative:** Can it be described without accusing someone, assigning motive, or relying on a theory?
- **Appropriate to refer:** Is an investigating agency or official tip channel the proper recipient?
- **Safe to handle:** Can the information be transmitted without exposing unnecessary private or sensitive information?

If these conditions are not met, mark the escalation `verified_non_actionable` and return to the normal workflow if otherwise appropriate.

## Private evidence packet

A referral packet should be short and factual. Include only:

- the missing-person name and official case identifiers;
- the specific potentially new observation;
- the exact supporting sources and URLs;
- a clear fact-versus-inference distinction;
- any material source conflict;
- what Trace-TN independently rechecked;
- contact information only if the official channel requires it.

Do not include suspect theories, private-person dossiers, unrelated criminal history, data-broker material, or speculative narrative.

## Agency referral rules

- Use the investigating agency, TBI/FBI/NCMEC channel, NamUs contact, or another clearly appropriate official route.
- Do not contact private individuals connected to the case to test the observation.
- Do not repeatedly submit the same information or pressure an agency for a response.
- Preserve the date, recipient/channel, and a concise description of what was sent.
- A referral does not establish that the information is correct, new to investigators, or significant to the underlying case.

## Public disclosure hold

`review_required`, `referral_recommended`, and `referred` default to **Public disclosure hold: yes** unless a human reviewer explicitly determines otherwise.

While a hold is active:

- do not add the escalated material to `docs/`;
- do not promote it into a public CASE narrative;
- do not publish the escalation record;
- run `python3 scripts/check_escalation_holds.py` before public regeneration or publication work.

Use `python3 scripts/build-public.py` as the canonical generated-public-output command. It runs the escalation-hold check before invoking the existing candidate-page generator, so an active hold stops generated public output before files are written.

## Storage

Escalation records live under `research/escalations/` and are excluded from the public Pages build. They are internal research records, even after an agency referral.

## Guiding rule

Trace-TN may surface a connection. It must not turn that connection into an accusation or an amateur investigation. When something may genuinely matter, the project slows down, verifies it, sends it to the proper authority when warranted, and documents the process carefully.