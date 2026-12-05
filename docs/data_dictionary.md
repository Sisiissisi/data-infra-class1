
# Data dictionary · Manhattan Sidewalk Shed Permits

## Part 1 · About the project

**Project:** Manhattan Sidewalk Shed Permit Explorer.
An AI-powered application for exploring sidewalk shed
permit records, renewal patterns, and geographic distribution.

**Source:** NYC Open Data — DOB NOW: Build – Approved Permits.

**Dataset:** https://data.cityofnewyork.us/d/rbx6-tga4

**API documentation:** https://dev.socrata.com/docs/endpoint

**Geographic coverage:** Manhattan only.

**Time coverage:** A rolling 365-day window based on permit issuance dates.

**Refreshed:** Daily through GitHub Actions. The pipeline
can also be run manually.

**Removed on purpose:** Records outside Manhattan, records
that are not sidewalk shed permits, and records outside
the selected time period are excluded. Exact duplicate
records are removed to avoid double counting.

**Storage:** MotherDuck.

**Unit of analysis:** Permit records, not individual
physical sidewalk sheds.


## Part 2 · Published tables

### Table 1: `course.main.shed_permits_clean`

**What it is:** The clean table.

**One row is:** One distinct sidewalk shed permit record
in Manhattan, including initial permits and renewals.

**Built from:** Raw permit records collected from the
DOB NOW: Build – Approved Permits API.


#### Columns

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| work_permit | VARCHAR | Permit identifier. The same permit may have multiple records. | Text | M01412019-S1-SH |
| sequence_number | BIGINT | Sequence number associated with a permit record | Integer | 1 |
| filing_reason | VARCHAR | Reason for filing the permit, used to distinguish initial permits from renewal permits | Initial Permit; Renewal Permit Without Changes; Renewal Permit with Changes | Renewal Permit Without Changes |
| work_type | VARCHAR | Type of construction work | Sidewalk Shed | Sidewalk Shed |
| borough | VARCHAR | Borough where the permit is located | Manhattan only | Manhattan |
| bin | VARCHAR | Building Identification Number. Identifies an individual building. | Building ID | 1084726 |
| community_board | VARCHAR | Geographic identifier for a community district or joint interest area | 101–112; 164; 208; may be NULL | 108 |
| issued_date | TIMESTAMP | Date when the permit was issued | Date and time | 2026-11-20 |
| expired_date | TIMESTAMP | Date when the permit expires | Date and time | 2027-01-01 |
| permit_status | VARCHAR | Status of the permit | Status category | Permit Issued |


#### Important definitions

**Building:** An individual building identified by its
Building Identification Number (`bin`). Multiple permit
records may belong to the same building.

**Community district:** The geographic area identified
by the `community_board` column. For geographic queries,
community district and community board area refer to
the same area. For example, Manhattan Community District 8
is represented by code 108.

**Permit record:** One record in the permit dataset.
A permit record does not necessarily represent one
physical sidewalk shed.



**Renewal:** A permit record is classified as a renewal when the `filing_reason` column contains "renewal", regardless of capitalization.

The current dataset contains two renewal categories:

- Renewal Permit Without Changes
- Renewal Permit with Changes

The pipeline identifies renewal records using the following SQL condition:

`LOWER(COALESCE(filing_reason, '')) LIKE '%renewal%'`

Initial Permit and missing filing reasons are not classified as renewals.



**Permit issuance date:** The date when a permit was
issued, not necessarily the date when a physical
sidewalk shed was installed.

#### Query guidance

- Use this table for building-level questions.
- Users do not need to know the term BIN to ask
  questions about buildings.
- Count distinct valid BINs to calculate the number
  of buildings.
- Calculate the average number of permit records per
  building using records with valid BINs divided by
  the number of distinct valid BINs.
- Report tied results when multiple buildings share
  the highest or lowest value.



### Table 2: `course.main.shed_by_district`

**What it is:** A geographic summary of sidewalk shed permit records by community board code.

**One row is:** One non-null community_board code represented in the Manhattan permit dataset.

**Built from:** `shed_permits_clean`


| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| community_board | VARCHAR | Geographic identifier for a community district or joint interest area | Board code | 108 |
| permit_records | BIGINT | Total number of permit records in the district | Count | 1204 |
| distinct_buildings | BIGINT | Number of distinct buildings identified by BIN | Count | 566 |
| distinct_permit_numbers | BIGINT | Number of distinct work_permit identifiers | Count | 707 |
| renewal_records | BIGINT | Number of permit records classified as renewals | Count | 841 |
| median_days_since_issue | DOUBLE | Median number of days between permit issuance and the pipeline run date | Days | Not yet verified |

#### Query guidance

- Use this table to compare sidewalk shed permit records across community districts.
- The terms "community district" and "community board area" refer to geographic areas identified by community_board.
- Use permit_records to compare the total number of permit records.
- Use distinct_buildings to compare the number of buildings represented in the dataset.
- Use renewal_records to compare the number of permit renewals.
- Calculate the renewal percentage for each district as renewal_records * 100.0 / permit_records.
- Report tied results when multiple districts share the same highest or lowest value.
- Records without community board information are excluded from this summary.
- A missing community district does not automatically mean that it has zero permit records.
- Median days since permit issuance does not represent the physical age of a sidewalk shed.


#### Geographic coverage

- Codes 101–112 represent the 12 regular Manhattan community districts.
- Code 164 represents Central Park, a Joint Interest Area.
- Code 208 represents Bronx Community District 8 and may be associated with Marble Hill.
- Records with missing community_board values are retained in the clean table but excluded from the district summary.
- Use codes 101–112 when comparing the 12 regular Manhattan community districts.
- Use shed_permits_clean for Manhattan-wide totals and percentages.




### Table 3: `course.main.shed_by_month`

**What it is:** A monthly summary of sidewalk shed permit records in Manhattan.

**One row is:** One issuance month represented in the available data window.

**Built from:** `shed_permits_clean`

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| issued_month | DATE | Month when the permits were issued | First day of the calendar month | 2026-11-01 |
| permit_records | BIGINT | Number of permit records issued during the month | Count | 970 |
| distinct_buildings | BIGINT | Number of distinct buildings identified by BIN during the month | Count | 914 |

#### Query guidance

- Use this table for monthly permit counts and comparisons over time.
- The issued_month column represents a calendar month, not a specific permit issuance date.
- Sort by issued_month when analyzing changes over time.
- Records without an issue date are excluded from this summary.
- The first and last months may be incomplete because of the rolling data window.
- Do not interpret differences between incomplete months as actual monthly growth or decline.
- Monthly permit counts do not represent the number of physical sidewalk sheds installed during each month.
- Do not add monthly distinct_buildings counts to calculate the total number of unique buildings, because the same building may appear in multiple months.



### Table 4: `course.main.shed_top_districts`

**What it is:** A ranking of the top 10 Manhattan community districts by the number of sidewalk shed permit records.

**One row is:** One of the 10 community districts with the highest number of permit records.

**Built from:** `shed_by_district`

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| community_board | VARCHAR | Geographic identifier for a community district or community board area | Board code | 108 |
| permit_records | BIGINT | Total number of permit records in the community district | Count | 165 |
| distinct_buildings | BIGINT | Number of distinct buildings identified by BIN | Count | 152 |
| renewal_records | BIGINT | Number of permit records classified as renewals | Count | 138 |
| median_days_since_issue | DOUBLE | Median number of days between permit issuance and the reference date | Days | 18 |

#### Query guidance

- Use this table to identify community districts with the highest number of sidewalk shed permit records.
- Rank community districts by permit_records.
- Community districts outside the top 10 are excluded from this table.
- When multiple districts share the same highest number of permit records, report them as tied.
- Use shed_by_district instead when comparing all community districts or checking tied results at the ranking cutoff.
- Do not use this table to calculate Manhattan-wide totals or percentages because it only includes the top 10 districts.
- A district that does not appear in this table does not necessarily have zero permit records.
- Median days since permit issuance does not represent the physical age of a sidewalk shed.


### Table 5: `course.main.shed_permit_history`

**What it is:** A summary of observed permit histories
and repeated renewal activity.

**One row is:** One work permit identifier associated
with one building BIN.

**Built from:** `shed_permits_clean`

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| work_permit | VARCHAR | Permit identifier | Text | M00653021-I1-SH |
| bin | VARCHAR | Building Identification Number | Building ID | 1042055 |
| permit_records | BIGINT | Number of observed permit records | Count | 2 |
| distinct_sequences | BIGINT | Number of distinct sequence numbers | Count | 2 |
| renewal_records | BIGINT | Number of observed renewal records | Count | 2 |
| initial_records | BIGINT | Number of observed initial permit records | Count | 0 |
| first_observed_issue_date | TIMESTAMP | Earliest issuance date observed in the dataset | Date and time | 2025-12-05 00:00:00 |
| latest_issue_date | TIMESTAMP | Latest issuance date observed in the dataset | Date and time | 2026-12-01 00:00:00 |
| observed_history_days | BIGINT | Days between the earliest and latest observed issuance dates | Days | 363 |

#### Query guidance

- Use this table for questions about repeated renewals
  and observed permit histories.
- Multiple permits may belong to the same building.
- The earliest observed issuance date is not necessarily
  the original permit issuance date.
- Zero initial records means that no initial permit was
  observed within the available data window.
- Observed history days do not represent the actual
  physical lifespan of a sidewalk shed.
- A history span of zero days does not mean that a
  sidewalk shed only existed for one day.

- Report tied results when ranking permit histories.

- A permit with two or more renewal records is classified as a repeatedly renewed permit.

- Each row represents a work_permit and BIN combination, not a physical sidewalk shed.

- Records without valid permit or building identifiers are excluded from this table.

- The observed history is limited to the available 365-day data window.

- The time between permit records does not prove continuous permit validity or continuous physical installation.

- Use the clean table when a question requires individual issuance dates, community district information, or filing reasons.






---

## Part 3 · What this data can't tell you

1. The dataset only covers Manhattan. It cannot compare sidewalk shed permits across different NYC boroughs.

2. The dataset covers a rolling 365-day window. It cannot provide complete permit histories before this period. The first and last calendar months may be incomplete, so their counts should not be directly compared with complete months.

3. A permit record does not necessarily represent one physical sidewalk shed. A single shed may have multiple permit records or renewals.

4. Repeated renewals may indicate continued permit activity, but they do not confirm how long a physical sidewalk shed has been in place.

5. Days since permit issuance do not represent the actual age of a sidewalk shed.

6. Permit counts are not adjusted for the total number of buildings or the size of each community district.

7. Building-level statistics only represent buildings included in the permit dataset, not all buildings in Manhattan.

8. A missing community district does not necessarily mean that it has zero permits.

9. The top 10 ranking table does not represent the complete distribution of permits across Manhattan.

10. Permit status does not independently confirm whether a physical sidewalk shed is currently installed.

11. Some permit records have missing community district information. These records are included in Manhattan-wide statistics but cannot be assigned to a specific community district.

12. The earliest observed permit issuance date is not necessarily the original issuance date. Permit histories may have started before the available data window.



## Part 4 · Example questions it can answer

1. Which five community districts have the most sidewalk shed permit records? (`shed_top_districts`)

2. Where are sidewalk shed permits most concentrated in terms of permit counts? (`shed_by_district`)

3. Which community districts have the most permit renewals? (`shed_by_district`)

4. What percentage of permit records are renewals? (`shed_permits_clean`)

5. How many permit records were issued in each month covered by the dataset? (`shed_by_month`)

6. Which buildings have more than one sidewalk shed permit record? (`shed_permits_clean`)

7. What is the average number of permit records per building represented in the dataset? (`shed_permits_clean`)

8. Which buildings have the most sidewalk shed permit records? (`shed_permits_clean`)

9. Which buildings have repeated sidewalk shed permit renewals? (`shed_permits_clean`)

10. Which community districts have the highest percentage of renewal records? (`shed_by_district`)

11. Which sidewalk shed permits have the longest observed permit history? (`shed_permit_history`)

12. Which permits have been renewed more than once? (`shed_permit_history`)

13. How many permits have at least two renewal records? (`shed_permit_history`)

14. Which buildings have permits with repeated renewals? (`shed_permit_history`)

15. What is the average observed history span among permits with multiple issuance dates? (`shed_permit_history`)





## Part 5 · Natural language interpretation

Users may ask questions without knowing the exact table names or column names.

| User language | Data interpretation |
|---|---|
| Sidewalk sheds | Sidewalk shed permit records as a proxy, not an exact physical count |
| Scaffolding | Sidewalk shed permit records when the user means sidewalk sheds |
| Building | An individual building identified by bin |
| Property | A building identified by bin, when appropriate |
| Community district | Geographic area identified by community_board |
| Community board area | Geographic area identified by community_board |
| Neighborhood | May refer to a community district, but the boundaries are not necessarily the same |
| Renewals or extensions | Renewal permit records identified using filing_reason |
| Recent permits | Permits issued within the available data window |
| Old permits | Days since permit issuance, not physical shed age |
| Most or highest | Rank by the relevant value and check for ties |
| Least or lowest | Rank by the relevant value and check for ties |
| How common | Count or percentage, depending on the question |
| How long sheds stay up | Permit history and repeated renewals as indirect indicators |

### Calculation rules

**Total permit records:** Count permit records rather than distinct buildings or distinct permit identifiers.

**Number of buildings:** Count distinct valid BINs.

**Average permit records per building:** Divide the number of permit records with valid BINs by the number of distinct valid BINs.

**Renewal percentage:** Divide the number of renewal records by the total number of permit records and multiply by 100. For Manhattan-wide calculations, use the complete clean table or a verified complete summary.

**Tied rankings:** Check whether multiple buildings or districts share the same highest or lowest value. Report tied results instead of selecting only one result.

**Zero records:** Do not assume that a missing community district has zero permit records. A complete district reference list is needed to identify districts with zero records reliably.

**Time periods:** Distinguish the last 30 days from the previous calendar month. Explain the time period used in the answer.

### Answer guidance

- Interpret everyday language without requiring users to know technical column names.
- Explain any assumptions when translating user questions into database concepts.
- Make sure written answers match the SQL results.
- Do not invent building names or street addresses.
- If the data cannot answer a question, explain the limitation and suggest a related question.
- Use simple language suitable for non-technical users.

