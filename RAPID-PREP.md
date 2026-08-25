# Trace-TN Rapid Prep Protocol (Pass 0)

## Purpose

Rapid Prep (Pass 0) is the intake and preflight verification baseline for candidate cases in Trace-TN before deep primary-source research (Pass 1).

Its goal is simple and strict: establish an accurate, reproducible, source-backed factual baseline for identity, disappearance date, location, physical descriptors, investigating agency, and current public status while eliminating hallucinated details, synthetic ranges, unverified narratives, and generic provenance.

---

## The 4 Rapid Prep Phases

Every candidate case entering Rapid Prep must pass through all four phases in strict sequence:

```
[ Phase A: Draft ] ➔ [ Phase B: Independent Verification ] ➔ [ Phase C: Verification Audit ] ➔ [ Phase D: Structural Checker ]
```

### Phase A — Draft

1. **Initial Intake**: Gather basic candidate information from authoritative initial sources (law enforcement bulletins, TBI alerts, NamUs, NCMEC, established local journalism, or established missing-person clearinghouses).
2. **Exact URL Capture**: Record the exact, direct URL for every source. Never use bare domain names (e.g. `https://www.facebook.com`), generic clearinghouse homepages (e.g. `https://www.namus.gov`), or generic news homepages as provenance for case facts.
3. **Preserve Conflicts**: When sources disagree on dates, ages, heights, or weights, record the exact competing values and attribute them to their respective sources. **Do not create synthetic ranges** (e.g., do not turn 110 lbs and 130 lbs into "110–130 lbs").
4. **Attribution**: Every factual assertion must be attributed to an explicit source ID (`SRC0001`, `SRC0002`, etc.).
5. **Restraint**: Do not include speculative narratives, unverified relationship details, suspect theories, or amateur claims.

### Phase B — Independent Verification

1. **Adversarial Source Re-check**: Independently reopen each recorded source URL and re-read the underlying source text against every field in the draft snapshot.
2. **Provenance Verification**: Verify that the exact URL directly supports the specific facts attributed to it. If a claim cannot be verified from the exact URL, remove the claim or replace the citation with an exact source.
3. **Identifier Check**: Confirm that all agency case numbers, NamUs IDs, NCMEC IDs, and NCIC numbers match official records exactly.
4. **Current Status Assessment**: Verify whether the case is currently listed as active/missing by official agencies or clearinghouses, and explicitly note any status gaps.

### Phase C — Verification Audit

1. **Verification Headers**: Set the case file metadata:
   - `Preflight disposition: rapid_prep_complete`
   - `Verification status: pass_0_verified`
2. **Audit Section**: Include a dedicated `## Pass 0 verification audit` section at the end of the file containing:
   - **Verification result**: Must be `PASS` or a qualified pass (e.g. `PASS WITH STATUS / PRIMARY-SOURCE GAP`, `PASS WITH PRIMARY-SOURCE GAP`).
   - **Method**: Explicit description of the verification method used.
   - **Corrections**: Specific list of corrections applied during verification (e.g. removed unverified claims, preserved conflicts, corrected URLs).
   - **Publication gate**: Clear statement regarding publication readiness (e.g. "Pass 0 verification is complete. This is an internal research record and is not a publication-ready CASE file.").

### Phase D — Structural Checker

1. **Automated Gate**: Run `python3 scripts/check_rapid_prep.py` to programmatically validate compliance with all Rapid Prep requirements.
2. **Zero Tolerance**: All Rapid Prep files in `research/in-progress/` must pass the structural check without errors or warnings before any public build can proceed.

---

## Rapid Prep File Structure Standard

Every Rapid Prep file in `research/in-progress/` must adhere to this standardized layout:

```markdown
# [Candidate Name] — Rapid Prep (Pass 0)

- Candidate ID: `CAND####`
- Preflight disposition: `rapid_prep_complete`
- Verification status: `pass_0_verified`
- Working status: Rapid Prep verified; [ready for Pass 1 research | notes]
- Date prepared: YYYY-MM-DD
- Last verified: YYYY-MM-DD

## Verified case snapshot

- **Full name:** [Name]
- **Missing date:** [Date or Source conflict]
- **Missing from:** [City, County, Tennessee]
- **Age at disappearance:** [Age]
- **Height:** [Height]
- **Weight:** [Weight]
- **Hair:** [Hair color]
- **Eyes:** [Eye color]
- **Investigating agency/contact:** [Agency and phone]
- **Current status:** [Current public status]
- **Tip contact:** [Tip line / phone]

## Verified circumstances

[Neutral, source-backed factual summary of disappearance circumstances.]

## Source log

### SRC0001 — [Source Title]
- **Publisher / Agency:** [Publisher / Agency name]
- **Source type:** [Type of source, e.g., Official state alert registry, Local journalism]
- **URL:** [Exact direct URL]
- **Published / Updated:** [Publication/retrieval dates]
- **Supported facts:** [Specific facts supported by this source]

## Discrepancies / items requiring verification

- [Preserved conflicting claims or items to verify in deeper research]

## Questions for deeper research

- [Targeted questions for Pass 1 research]

## Pass 0 verification audit

- **Verification result:** PASS
- **Method:** [Verification steps executed]
- **Corrections:** [Corrections made during audit]
- **Publication gate:** Pass 0 verification is complete. This is an internal research record and is not a publication-ready CASE file.
```

---

## Guardrails & Prohibited Practices

1. **No Immediate Completion**: Never mark a Rapid Prep record as complete (`rapid_prep_complete` / `pass_0_verified`) immediately upon drafting. Phase B independent verification and Phase C audit are mandatory.
2. **No Synthetic Ranges**: Do not average or merge conflicting numbers or dates into artificial ranges. Explicitly label them as `Source conflict`.
3. **No Generic URLs**: Top-level domains (e.g. `https://facebook.com`, `https://namus.gov`, `https://charleyproject.org`) are invalid as case provenance. Every URL must point to the specific case record or specific article. *Exception:* Legitimate central official active registry pages (such as `https://www.tn.gov/tbi/tennessees-missing-children/active-missing-child-alerts.html`) are permitted when the subject is actively listed on that page.
4. **No Unverified Speculation**: Never include suspect theories, family gossip, unverified social media posts, or investigative speculation in Rapid Prep records.
5. **No Public Regeneration Without Passing Gate**: `scripts/build-public.py` enforces `assert_rapid_prep_verified()` alongside escalation hold checks.
