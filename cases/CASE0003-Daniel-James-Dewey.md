# CASE0003 — Daniel James Dewey

This is the third Trace-TN manual pilot case. The initial pass is limited to official and primary public sources. CASE0003 is being used in part to test date semantics: a source may publish a date labeled simply as `MISSING` without establishing whether that date means last seen, reported missing, alert issued, or another case milestone.

## Case identification

- **Name:** Daniel James Dewey
- **Missing since:** March 26, 2022 on TBI's current Active Missing Adult Alerts page; the meaning of that date is not yet established as a last-seen date in the located primary record.
- **Tennessee connection:** Knoxville, Tennessee
- **Investigating agency/agencies:** Tennessee Bureau of Investigation maintains the active statewide Silver Alert. A local investigating agency has not yet been independently verified from a located case-specific primary source in this pass.
- **Current lead agency, if publicly stated:** Not established in the located primary sources.
- **Official identifiers:** NamUs #MP91856.
- **Current documented law-enforcement status:** Missing; Daniel remains listed on TBI's Active Missing Adult Alerts page under a Tennessee Silver Alert.
- **Status source:** SRC0001
- **Investigative classification/assessment, if publicly stated:** No additional classification located in the primary-source pass.
- **Other legal/civil status, if materially relevant:** None located.
- **Last checked:** August 12, 2026

## Primary source log

### SRC0001 — TBI Active Missing Adult Alerts: Daniel James Dewey

- **Publisher:** Tennessee Bureau of Investigation
- **Source type:** State law-enforcement missing-person alert page
- **Published:** Current active page; original alert publication date not stated on the page
- **Retrieved:** August 12, 2026
- **URL:** https://www.tn.gov/tbi/tennessees-missing-children/active-missing-adult-alerts.html

**Relevant factual notes**

- TBI currently lists Daniel James Dewey under a Tennessee Silver Alert.
- The page displays `MISSING: March 26, 2022`.
- The page lists age missing as 72.
- The page lists the missing-from location as Knoxville, Tennessee.
- The page lists Daniel as 6 feet tall, 190 pounds, with gray hair and blue eyes.
- The page does not define whether its `MISSING` date represents last-seen date, report date, alert date, or another date type.

### SRC0002 — NamUs Missing Person #MP91856

- **Publisher:** National Missing and Unidentified Persons System / U.S. Department of Justice
- **Source type:** Federal missing-person repository
- **Published:** Current public case page
- **Retrieved:** August 12, 2026
- **URL:** https://namus.nij.ojp.gov/missing-person-namus-mp91856

**Relevant factual notes**

- An official NamUs public page exists for missing-person record MP91856.
- The currently retrievable static public page identifies the record as `Missing Person / NamUs #MP91856`.
- Detailed case fields are presented through the NamUs application but did not render in the public web retrieval used for this research pass.
- No case-specific field hidden behind the non-rendered interface is treated as verified here.

### SRC0003 — Tennessee Silver Alert law / statewide protocol

- **Publisher:** State of Tennessee / Tennessee Bureau of Investigation
- **Source type:** State law and alert-program documentation
- **Published:** Public Chapter No. 350, approved 2021
- **Retrieved:** August 12, 2026
- **URL:** https://www.tn.gov/content/dam/tn/tbi/documents/pc0350%20%281%29%20%28002%29.pdf

**Relevant factual notes**

- Tennessee's Silver Alert program applies to qualifying missing citizens whose circumstances indicate danger or inability to return to safety without assistance.
- The law distinguishes the time a person is reported missing, local-law-enforcement notification to TBI, NCIC entry, and distribution of an alert to media.
- The law also requires an alert to include available descriptive information such as the location last seen.
- This source is program context, not case-specific evidence about Daniel's exact chronology.

## Reputable secondary source log

No secondary sources have been incorporated in this initial CASE0003 pass.

## Timeline

| Date/time | Event | Source | Notes |
|---|---|---|---|
| March 26, 2022 | Date displayed by TBI as `MISSING` | SRC0001 | The located primary page does not define the semantic meaning of this date. It is not yet labeled by Trace-TN as last seen, reported missing, or alert issued. |
| August 12, 2026 | Daniel remains on TBI's Active Missing Adult Alerts page | SRC0001 | Supports current documented missing / active-alert status as of this research pass. |

## Discrepancies, corrections, and evolving understanding

No true source contradiction has been established in the primary-source pass.

The date issue identified below is currently a semantic ambiguity, not a discrepancy.

## Public-source coverage gaps

- The located case-specific primary sources do not establish Daniel's last confirmed sighting date or time.
- The located case-specific primary sources do not establish the date or time he was first reported missing to local law enforcement.
- The located case-specific primary sources do not establish the original Silver Alert issuance timestamp.
- The located primary sources do not establish which local agency currently has investigative responsibility.
- The public NamUs page confirms MP91856 exists, but detailed case fields did not render through the web retrieval available to this pass.

A gap in these public sources is not evidence that the underlying investigation lacks this information.

## Research observations

### OBS0001 — A generic `MISSING` date should not be normalized into `last_seen_date`

- **Observation:** TBI displays March 26, 2022 under the generic label `MISSING`, while the page does not define that value as the last time Daniel was physically seen.
- **Based on:** SRC0001
- **Why it may matter:** A database or researcher that automatically maps every generic missing date to a `last_seen_date` field can create a false chronology even while copying the source value accurately.
- **Status:** Source-supported methodological observation.

### OBS0002 — Related case dates can represent different events without conflicting

- **Observation:** Tennessee's Silver Alert protocol itself distinguishes receiving a missing-person report, notifying TBI, entering information into NCIC, distributing an alert, and providing a last-seen location.
- **Based on:** SRC0003
- **Why it may matter:** If later sources give Daniel different March 2022 dates, those dates should first be classified by event type before Trace-TN decides whether a contradiction exists.
- **Status:** Source-supported methodological observation.

### OBS0003 — Current publication metadata must not be mistaken for historical case chronology

- **Observation:** NamUs's current public web page exposes current-site metadata while its detailed case fields are application-rendered and were not available in this retrieval.
- **Based on:** SRC0002
- **Why it may matter:** Page creation, migration, crawl, or publication metadata should not be treated as the date a missing-person case began or was first entered into NamUs without explicit support.
- **Status:** Source-supported methodological observation.

## Open questions

- What is Daniel's last independently confirmed sighting date and time?
- When was Daniel first reported missing to local law enforcement?
- When was the Silver Alert first issued?
- Does TBI's `MISSING: March 26, 2022` field correspond to the report date, alert date, another administrative date, or a general missing-since date?
- Which local law-enforcement agency is the investigating agency, and is it still the current lead?
- Can the public NamUs fields for MP91856 be independently rendered and verified without relying on secondary reproductions?
- Is there a case-specific primary source that supplies an NCIC or local case number?

## Privacy review

- No residential address, private contact information, or unnecessary personal detail is reproduced.
- No relatives, neighbors, witnesses, or other private individuals are named or profiled in this primary-source pass.
- No theory is offered about why Daniel disappeared or what happened afterward.
- The active Silver Alert is treated as status evidence without inferring facts not displayed by TBI.
- The March 26 date is preserved exactly as TBI labels it rather than being silently converted into a last-seen date.
