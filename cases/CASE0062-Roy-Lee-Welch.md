# CASE0062 — Roy Lee Welch

Converted from the CAND0113 tier-only candidate entry (Tier 3 verification completed December 26, 2026). Primary-source findings and reputable secondary reporting are kept separate so later reporting does not silently overwrite the underlying official record.

## Case identification

- **Name:** Roy Lee Welch
- **Missing since:** September 4, 2015 (NamUs `dateoflastcontact`, OLN update; sister reported last contact August 28, 2015)
- **Tennessee connection:** Oakdale, Morgan County, Tennessee
- **Investigating agency/agencies:** Morgan County Sheriff's Office; Tennessee Bureau of Investigation (TBI)
- **Current lead agency, if publicly stated:** Morgan County Sheriff's Office (`423-346-6262`) and Tennessee Bureau of Investigation
- **Official identifiers:** NamUs MP39673; Morgan County Sheriff's Office case #16-01203; TBI case #CV-92A-00005; Doe Network 7162DMTN
- **Current documented law-enforcement status:** Missing. NamUs `MP39673` remains `Published` (modified `2026-04-01`) as re-verified December 26, 2026.
- **Status source:** SRC0001
- **Investigative classification/assessment, if publicly stated:** None located.
- **Other legal/civil status, if materially relevant:** None located.
- **Research status:** Complete for now.
- **Last checked:** December 26, 2026

## Primary source log

### SRC0001 — NamUs Missing Person Case #MP39673 (OJP NamUs Dataset API)

- **Publisher:** National Missing and Unidentified Persons System (NamUs), National Institute of Justice, U.S. Department of Justice
- **Source type:** Federal official missing-person repository (official / primary)
- **Published:** Current active listing; API metadata `modifieddatetime: 2026-04-01T13:38:47.000`
- **Retrieved:** December 26, 2026
- **URL:** https://namus.nij.ojp.gov/case/MP39673
- **API endpoint:** https://api.ojp.gov/ojpdataset/v1/ffvt-bfb5.json?firstname=Roy&lastname=Welch

**Relevant factual notes**

- Full name recorded as `Roy Lee Welch`.
- Status: `Published` (`MP39673`).
- Age missing: `50`; current age: `60`.
- Physical description: male, White / Caucasian, 72–75 inches, 180–220 lbs, brown hair (head could be bald; possible goatee), brown eyes, blue earring in left ear, scar on face, tattoos on right arm and right upper arm.
- Date of last contact: `2015-09-04` (narrative notes his sister reported last contact on `August 28, 2015`, and his OLN was updated `September 4, 2015`).
- Location: `Oakdale, Morgan County, TN` (`37829`).
- Investigating agencies: Morgan County Sheriff's Office (`423-346-6262`, case `#16-01203`, reported `Mar 11, 2016`) and Tennessee Bureau of Investigation (case `#CV-92A-00005`).

## Reputable secondary source log

### SEC0001 — The Doe Network: Case File 7162DMTN

- **Publisher:** The Doe Network
- **Published:** Archival profile
- **Retrieved:** December 26, 2026 (HTTP 200 JS shell without rendered case text in static HTML)
- **URL:** https://www.doenetwork.org/cases/software/mp-main.html?id=7162DMTN
- **Attribution:** Archival missing-person database.

**Relevant reported statements**

- Static HTML shell loads `id=7162DMTN`, confirming the Doe Network identifier without static body text.

## Timeline

| Date/time | Event | Source | Notes |
|---|---|---|---|
| August 28, 2015 | Sister's last contact with Roy Lee Welch | SRC0001 | Recorded in NamUs narrative; used as `missing_date` in candidate CSV. |
| September 4, 2015 | OLN updated; recorded as NamUs `dateoflastcontact` | SRC0001 | Official NamUs `dateoflastcontact: 2015-09-04`. |
| March 11, 2016 | Case reported to Morgan County Sheriff's Office | SRC0001 | NamUs `AgencyDateReported: Mar 11, 2016`; case `#16-01203`. |

## Discrepancies, corrections, and evolving understanding

### DIS0001 — Date normalization (`2015-08-28` vs. `2015-09-04`)

- Candidate CSV uses `2015-08-28` (sister's last contact), whereas NamUs `MP39673` (`SRC0001`) uses `2015-09-04` (OLN update) as `dateoflastcontact` while documenting both dates in the narrative. Candidate CSV also omitted `namus_id` (`MP39673`), `age_at_disappearance` (`50`), and `investigating_agency`.

## Public-source coverage gaps

- Doe Network (`SEC0001`) served a JS-only shell without static text on December 26, 2026.

## Research observations

### OBS0001 — Dual state/local case numbers

- NamUs `MP39673` (`SRC0001`) records both Morgan County Sheriff's Office (`16-01203`) and TBI (`CV-92A-00005`) case identifiers.

## Escalation review

- **Escalation status:** None.

## Open questions

- What happened to Roy Lee Welch after September 4, 2015?

## Privacy review

- No private third-party names or residential addresses are included.
