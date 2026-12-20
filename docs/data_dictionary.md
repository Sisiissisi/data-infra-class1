

# Data dictionary · NYC Active Sidewalk Shed Permits

## Part 1 · About the project

**Project:** NYC Active Sidewalk Shed Explorer.

This project explores the spatial distribution, permit age,
and long-standing sidewalk sheds across New York City.

**Source:** NYC Department of Buildings (DOB) — Active
Sidewalk Shed Permits.

Official website:
https://www.nyc.gov/assets/buildings/html/sidewalk-shed-map.html

CSV data source:
https://nycdob.github.io/ActiveShedPermits/data/Active_Sheds2.csv

**Geographic coverage:** All five NYC boroughs:
Manhattan, Brooklyn, Bronx, Queens, and Staten Island.

**Time coverage:** The latest available snapshot of
actively permitted sidewalk sheds. This is not a
historical record of all sidewalk sheds.

**Refreshed:** The pipeline attempts to download,
validate, transform, and publish the latest DOB
snapshot daily through GitHub Actions.

If validation fails, the last successfully published
snapshot remains available in MotherDuck.

**Removed on purpose:** No boroughs are excluded.
Only fields relevant to this project are selected.
Invalid coordinates and nonpositive shed lengths are
converted to NULL rather than removing entire records.

**Storage:** MotherDuck.

**Unit of analysis:** One active sidewalk shed
job-building record, identified by the combination
of job_number and bin.

A single job may be associated with multiple buildings.
One record does not necessarily represent one
individual physical sidewalk shed.

### Important definitions

**Active sidewalk shed:** A sidewalk shed represented
in DOB's current active permit dataset.

**Permit age:** The official Age value provided by
NYC DOB, measured in days. It represents the reported
age of an active permit, not independently verified
physical installation time.

**Long-standing:** An active permit record with an
age of at least 1095 days (approximately three years).
This is a threshold defined for this project.

**Building:** A building identified by its BIN
(Building Identification Number).

**Address:** The combination of house number and
street name. Use the borough to distinguish addresses
in different parts of NYC.

**Community district:** A geographic area represented
by the community_board column. Some codes may represent
special geographic areas rather than regular community
districts.

---

## Part 2 · Published tables

### Table 1: `course.main.active_sheds_clean`

**What it is:** The clean table containing active
sidewalk shed permit records across NYC.

**One row is:** One active sidewalk shed job-building
record, identified by the combination of job_number
and bin.

**Built from:** The official DOB Active Sidewalk
Shed Permits CSV.


| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| job_number | VARCHAR | Identifier of an active permit job; may appear in multiple records | Text identifier | Job number |
| borough | VARCHAR | Borough where the job is located | Five NYC boroughs | MANHATTAN |
| bin | VARCHAR | Building Identification Number; forms the record key together with job_number | Building identifier | BIN code |
| community_board | VARCHAR | Community district or special geographic code | Geographic code | 108 |
| first_permit_date | DATE | First permit date reported by DOB | Date | 2010-09-29 |
| snapshot_date | DATE | Date represented by the dataset | Date | 2026-12-04 |
| permit_expiration_date | DATE | Reported permit expiration date | Date | YYYY-MM-DD |
| age_days | BIGINT | Official permit age | Days | 5909 |
| age_years | DOUBLE | Official permit age divided by 365 | Approximate years | 16.19 |
| linear_feet | DOUBLE | Reported linear length of the shed | Feet or NULL | Numeric value |
| latitude | DOUBLE | Latitude of the permit location | Decimal degrees or NULL | Numeric value |
| longitude | DOUBLE | Longitude of the permit location | Decimal degrees or NULL | Numeric value |
| house_number | VARCHAR | Building house number | Text | 605 |
| street_name | VARCHAR | Street name | Text | EAST 9 STREET |
| address | VARCHAR | Combined house number and street name | Text | 605 EAST 9 STREET |
| source_system | VARCHAR | Original DOB permit system | BIS or DOB NOW | BIS |
| activity | VARCHAR | Associated construction activity | Source categories | Local Law 11 |
| commercial | VARCHAR | Commercial zoning classification | Source categories | Source value |
| job_status | VARCHAR | Current job status reported by DOB | Source categories | Source value |
| age_group | VARCHAR | Permit age category | Five age groups | 5 years or more |
| is_longstanding | BOOLEAN | Whether permit age is at least 1095 days | TRUE or FALSE | TRUE |

#### Query guidance

- Use this table for citywide totals, individual
  addresses, buildings, permit ages, and maps.
- Use COUNT(*) to calculate active job-building records.
- Use COUNT(DISTINCT job_number) to calculate distinct
  active jobs.
- Use COUNT(DISTINCT bin) to calculate distinct buildings.
- Do not interpret record counts as distinct physical
  sidewalk shed counts.
- Use age_days for precise age comparisons.
- Use age_years for approximate year-based descriptions.
- Use is_longstanding for records aged at least
  three years.
- Use latitude and longitude for map questions.
- Exclude missing coordinates only from map queries,
  not from citywide record counts.
- Exclude NULL lengths from length calculations.
- Address searches should be case-insensitive.
- Report all tied results when multiple records
  share the highest or lowest value.

#### Record identifiers and counting

The combination of job_number and bin is used
as the record key.

A single job number may be associated with
multiple building identification numbers.

Job-building records, distinct jobs, and distinct
buildings are different units of analysis.

Mean and median ages in the summary tables are
calculated at the job-building record level.

#### Length limitation

Multiple records associated with the same job
may contain the same reported shed length.

The sum of linear_feet represents the sum of
reported record-level lengths.

This sum may overcount physical sidewalk shed
length and should not be interpreted as verified
physical coverage.

#### Address matching

Official DOB address formats may differ from
the addresses entered by users.

- Use house_number, street_name, and borough
  together for address-level searches.

- Use BIN to identify individual buildings.

- DOB street names may omit ordinal suffixes
  such as ST, ND, RD, and TH after street numbers.

- Address values may contain multiple spaces
  between street name components.

- Normalize capitalization, whitespace,
  ordinal suffixes, and common street abbreviations
  before matching addresses.

- Preserve meaningful hyphens in house numbers,
  especially for Queens addresses.

- Do not rely on exact matching of the
  combined address column.

**Verified example:**

| Field | Value |
|---|---|
| User-entered address | 605 East 9th Street |
| house_number | 605 |
| street_name after normalization | EAST 9 STREET |
| borough | MANHATTAN |
| job_number | 120486633 |
| age_days | 5909 |
| age_years | 16.19 |
| first_permit_date | 2010-09-29 |

The following SQL query was successfully tested
in MotherDuck:

```sql
SELECT
    job_number,
    address,
    borough,
    age_days,
    age_years,
    first_permit_date
FROM course.main.active_sheds_clean
WHERE borough = 'MANHATTAN'
  AND TRIM(house_number) = '605'
  AND regexp_replace(
      UPPER(TRIM(street_name)),
      '[[:space:]]+',
      ' ',
      'g'
  ) = 'EAST 9 STREET';
```

This example demonstrates how address normalization
can improve the accuracy of AI-generated SQL.

The permit age shown above is from the tested
data snapshot and may change with daily updates.

A failed address search does not necessarily
mean that no active permit exists at that location.


### Table 2: `course.main.active_sheds_by_borough`

**What it is:** A geographic summary comparing
NYC's five boroughs.

**One row is:** One NYC borough.

**Built from:** active_sheds_clean.

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| borough | Text | NYC borough | Five boroughs | MANHATTAN |
| active_records | Integer | Number of active permit jobs | Count | 2888 |
| distinct_buildings | Integer | Number of distinct BINs | Count | 2754 |
| average_age_days | Numeric | Mean permit age | Days | 603.1 |
| median_age_days | Numeric | Median permit age | Days | 371.5 |
| maximum_age_days | Numeric | Highest permit age | Days | 5909 |
| longstanding_records | Integer | Records aged at least 1095 days | Count | Nonnegative integer |
| longstanding_percentage | Numeric | Share of records aged at least 1095 days | Percent, 0-100 | Percentage |
| total_linear_feet | Numeric | Sum of valid reported record-level lengths; may include repeated job lengths | Feet | Positive number |

#### Query guidance

- Use this table when comparing boroughs.
- Distinguish the number of records from the
  percentage of long-standing records.
- A borough with more records does not necessarily
  have older permits.
- Do not calculate a citywide average by taking
  the simple average of borough averages.
- Use active_sheds_clean for citywide mean and
  median permit ages.

---

### Table 3: `course.main.active_sheds_by_district`

**What it is:** A summary of active sidewalk shed
permit records by borough and community board code.

**One row is:** One borough and community_board
combination represented in the dataset.

**Built from:** active_sheds_clean.

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| borough | Text | NYC borough | Five boroughs | MANHATTAN |
| community_board | Text | Community district or geographic code | Geographic code | 108 |
| active_records | Integer | Number of active permit records | Count | Nonnegative integer |
| distinct_buildings | Integer | Number of distinct BINs | Count | Nonnegative integer |
| average_age_days | Numeric | Mean permit age | Days | Numeric value |
| median_age_days | Numeric | Median permit age | Days | Numeric value |
| maximum_age_days | Numeric | Highest permit age | Days | Numeric value |
| longstanding_records | Integer | Records aged at least 1095 days | Count | Nonnegative integer |
| longstanding_percentage | Numeric | Share of long-standing records | Percent, 0-100 | Percentage |
| total_linear_feet | Numeric | Sum of valid reported record-level lengths; may include repeated job lengths | Feet | Numeric value |

#### Query guidance

- Interpret community board and community district
  as the community_board field when appropriate.
- Use both borough and community_board when
  identifying a geographic group.
- Special geographic codes may appear in this table.
- Do not interpret the number of rows as the official
  number of NYC community districts.
- Missing community board codes are excluded from
  this summary but retained in the clean table.
- Counts are not normalized by population,
  district area, or number of buildings.
- A district missing from this table cannot
  automatically be classified as having zero sheds.

---


#### Geographic data quality

- NYC has 59 regular community districts.
- The district summary contains 63 borough and
  community board combinations in the tested snapshot.
- Three nonstandard community board codes were
  identified: 164, 481, and 484.
- One record has a geographic inconsistency:
  its borough is Manhattan, but its community
  board code is 208, which belongs to the Bronx.
- These issues affect seven records in total.
- All seven records are retained to preserve
  data completeness.
- For comparisons of regular community districts,
  exclude nonstandard codes and codes that do
  not match their reported borough.
- Do not reassign geographic codes without
  additional evidence.
- These counts may change with daily updates.


### Table 4: `course.main.active_sheds_by_age`

**What it is:** The distribution of active permit
records across five age categories.

**One row is:** One permit age category.

**Built from:** active_sheds_clean.

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| age_group | Text | Permit age category | Five categories | Less than 1 year |
| age_group_order | Integer | Logical order of age categories | 1-5 | 1 |
| active_records | Integer | Number of records in the category | Count | 3317 |
| percentage_of_total | Numeric | Share of all NYC active records | Percent, 0-100 | 52.05 |
| average_age_days | Numeric | Mean age within the category | Days | 149.8 |
| total_linear_feet | Numeric | Sum of valid reported record-level lengths; may include repeated job lengths | Feet | 663879 |

#### Age categories

| Category | Age in days |
|---|---|
| Less than 1 year | 0-364 |
| 1-2 years | 365-729 |
| 2-3 years | 730-1094 |
| 3-5 years | 1095-1824 |
| 5 years or more | 1825 or more |

#### Query guidance

- Use age_group_order to sort age categories.
- Use this table for age distribution charts.
- Combine the last two categories to calculate
  records aged at least three years.
- Use active_sheds_clean for age thresholds that
  do not match the predefined categories.
- This distribution is not a historical time series.

---

### Table 5: `course.main.active_sheds_by_activity`

**What it is:** A comparison of permit age and
record counts by associated construction activity.

**One row is:** One activity category.

**Built from:** active_sheds_clean.

| Column | Type | What it means | Units or allowed values | Example |
|---|---|---|---|---|
| activity | Text | Reported activity category | Source categories or Unknown | Local Law 11 |
| active_records | Integer | Number of active records | Count | Nonnegative integer |
| average_age_days | Numeric | Mean permit age | Days | Numeric value |
| median_age_days | Numeric | Median permit age | Days | Numeric value |
| maximum_age_days | Numeric | Highest permit age | Days | Numeric value |
| longstanding_records | Integer | Records aged at least 1095 days | Count | Nonnegative integer |
| longstanding_percentage | Numeric | Share of long-standing records | Percent, 0-100 | Percentage |

#### Query guidance

- Use this table to compare activity categories,
  including Local Law 11 and Construction or Maintenance.
- Use median_age_days to compare typical permit ages.
- Use longstanding_percentage to compare the share
  of long-standing records between activities.
- Differences between activities describe an
  association, not a causal relationship.

---

### Table 6: `course.main.active_sheds_longstanding`

**What it is:** A subset of active permit records
with an official permit age of at least 1095 days.

**One row is:** One active sidewalk shed job-building
record classified as long-standing.

**Built from:** active_sheds_clean, filtered by
is_longstanding = TRUE.

**Columns:** This table contains all 21 columns
described in Table 1, with identical meanings,
types, and units.

#### Query guidance

- Use this table to identify long-standing permits.
- Rank records by age_days to identify the oldest
  active permits.
- Use address and borough to describe locations.
- Use latitude and longitude to map records.
- Count rows for long-standing job-building records.
- Count distinct job numbers for distinct long-standing jobs.
- Count distinct BINs for affected buildings.
- Use active_sheds_clean as the denominator when
  calculating the citywide long-standing percentage.
- Do not treat this subset as the entire dataset.

---

## Part 3 · What this data can't tell you

1. The dataset is a current snapshot of active
   permits. It does not contain the complete history
   of sidewalk sheds that have already been removed.

2. Permit age does not independently confirm the
   actual physical installation or removal date
   of a sidewalk shed.

3. A single job may be associated with multiple
   buildings. Job-building records, distinct jobs,
   and distinct buildings do not necessarily represent
   the number of physical sidewalk sheds.

4. The dataset cannot calculate the number of
   historical permit renewals because it does not
   contain individual renewal records.

5. A single snapshot cannot show monthly changes
   in the total number of active sheds.

6. The data does not explain why a specific shed
   has remained for a long time.

7. Counts are not adjusted for population,
   district area, street length, or the total
   number of buildings.

8. The dataset does not directly measure pedestrian
   accessibility, public safety, or residents'
   experiences.

9. Some locations or shed lengths may be invalid
   or unavailable. These values are treated as NULL.

10. Results may change when the daily snapshot
    is updated.
---

## Part 4 · Example questions it can answer

1. How many active sidewalk shed permit records
   are there in NYC? (active_sheds_clean)

2. Which borough has the most active sidewalk
   shed records? (active_sheds_by_borough)

3. Which borough has the highest median permit
   age? (active_sheds_by_borough)

4. Which community districts have the most
   long-standing records? (active_sheds_by_district)

5. What percentage of active sidewalk shed
   records are at least three years old?
   (active_sheds_clean)

6. How are active sidewalk shed records distributed
   across different age groups? (active_sheds_by_age)

7. Where are the oldest active sidewalk shed
   permits located? (active_sheds_longstanding)

8. Which active permits have an age of more than
   ten years? (active_sheds_longstanding)

9. Do Local Law 11 records have a higher median
   permit age than construction or maintenance
   records? (active_sheds_by_activity)

10. Which buildings have multiple active sidewalk
    shed permit jobs? (active_sheds_clean)

11. What is the total reported length of active
    sidewalk sheds in Manhattan? (active_sheds_clean)

12. Where are long-standing sidewalk sheds located
    in Brooklyn? (active_sheds_longstanding)

### Natural language interpretation

Users may ask questions without knowing technical
table or column names.

| User language | Data interpretation |
|---|---|
| Sidewalk sheds or scaffolding | Active sidewalk shed permit records, as a proxy |
| Building or property | Building identified by BIN |
| Location | Address, borough, latitude and longitude |
| Neighborhood | Community district, when appropriate |
| Borough | borough |
| Community board or community district | community_board |
| How old | age_days or age_years |
| Oldest or longest-standing | Highest age_days |
| Long-standing | age_days >= 1095 |
| Typical age | Median permit age |
| Average age | Mean permit age |
| How common | Count or percentage of records |
| How much sidewalk is covered | Reported linear feet, not surface area |
| Currently active | Included in the latest DOB snapshot |

### General query rules

- Answer questions using the published active_sheds
  tables only.
- Do not use the previous historical permit tables.
- Use the latest successfully published snapshot.
- Distinguish job-building record counts, distinct
  job counts, and distinct building counts.
- Do not interpret reported total lengths as verified
  physical sidewalk shed coverage.
- Do not sum distinct job counts across geographic
  groups to calculate citywide distinct jobs.
- Distinguish counts, percentages, and averages.
- Do not confuse record counts with building counts.
- Do not confuse permit age with physical shed duration.
- Check for tied results when ranking records.
- Use plain language for non-technical users.
- Explain important assumptions and limitations.
- If the data cannot answer a question, explain why
  instead of guessing.
- Make sure the written answer matches the SQL results.
