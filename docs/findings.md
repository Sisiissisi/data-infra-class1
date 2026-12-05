# Findings report

Three things your data shows, each backed by one of your published tables.
Next week you'll ask your AI app these questions and check whether it gets the same answers.


## Finding 1: Distribution of Active Sidewalk Shed Permits

**What I found:**

Manhattan has the highest number of active sidewalk
shed permit records, with 2,888 records covering
2,754 distinct buildings, accounting for approximately
45.32% of all active permit records in NYC.
Brooklyn ranks second with 1,532 records.

**From table:** `course.main.active_sheds_by_borough`

**The query or row that shows it:**

```sql
SELECT
    borough,
    active_records,
    distinct_buildings
FROM course.main.active_sheds_by_borough
ORDER BY active_records DESC;
```

**A question a user could ask the app to discover this:**

Which NYC borough has the most active sidewalk
shed permit records?


## Finding 2: Geographic Differences in Permit Age

**What I found:**

Although Manhattan has the highest number of active
permit records, the Bronx has the highest average
permit age of 676.5 days and the highest median
permit age of 438.5 days. This shows that the number
of active permit records and their ages do not
necessarily follow the same geographic pattern.

**From table:** `course.main.active_sheds_by_borough`

**The query or row that shows it:**

```sql
SELECT
    borough,
    average_age_days,
    median_age_days
FROM course.main.active_sheds_by_borough
ORDER BY average_age_days DESC;
```

**A question a user could ask the app to discover this:**

What is the average permit age of sidewalk sheds
in each NYC borough?


## Finding 3: Long-standing Sidewalk Shed Permits

**What I found:**

Among 6,373 active sidewalk shed permit records,
971 have a reported permit age of at least three
years, accounting for 15.24% of all records.
In addition, 346 records have a permit age of
at least five years, while 52.05% of all records
have a permit age of less than one year.

**From table:** `course.main.active_sheds_by_age`

**The query or row that shows it:**

```sql
SELECT
    age_group,
    active_records,
    percentage_of_total
FROM course.main.active_sheds_by_age
ORDER BY age_group_order;
```

**A question a user could ask the app to discover this:**

What percentage of active sidewalk shed permit
records in NYC are at least three years old?


## Finding 4: Locations of the Oldest Active Permits

**What I found:**

The oldest active sidewalk shed permit record is
located at 605 East 9th Street in Manhattan, with
a reported permit age of 5,909 days, or approximately
16.19 years. Its first permit date was September 29,
2010, although this does not independently confirm
the actual physical installation date of the shed.

**From table:** `course.main.active_sheds_longstanding`

**The query or row that shows it:**

```sql
SELECT
    address,
    borough,
    age_days,
    age_years,
    first_permit_date
FROM course.main.active_sheds_longstanding
ORDER BY age_days DESC, job_number
LIMIT 10;
```

**A question a user could ask the app to discover this:**

Where are the ten oldest active sidewalk shed
permits in NYC?


## Finding 5: Permit Age by Construction Activity

**What I found:**

Active sidewalk shed permit records associated
with Local Law 11 have an average permit age of
736.1 days, compared to 466.8 days for construction
or maintenance records. This suggests an association
between construction activity and permit age,
but does not establish a causal relationship.

**From table:** `course.main.active_sheds_by_activity`

**The query or row that shows it:**

```sql
SELECT
    activity,
    active_records,
    average_age_days,
    median_age_days
FROM course.main.active_sheds_by_activity
ORDER BY average_age_days DESC;
```

**A question a user could ask the app to discover this:**

Do Local Law 11 sidewalk shed permits have longer
permit ages than construction or maintenance permits?


---

## What this data can't tell you

The dataset counts active sidewalk shed permit jobs
rather than individual physical sidewalk sheds.
One building may have multiple active permit records.

The dataset represents the latest available snapshot
of active permits. It does not include the complete
history of sidewalk sheds that have already been
removed. Therefore, it cannot show historical changes
in the total number of active sidewalk sheds or
the frequency of permit renewals.

The reported permit age does not independently
confirm how long a physical sidewalk shed has
been continuously installed.

Geographic counts are not normalized by population,
land area, street length, or the total number
of buildings. A borough with more active permit
records does not necessarily have a higher density
of sidewalk sheds.

Some records contain nonstandard community board
codes or inconsistent borough-district combinations.
These records are retained in citywide statistics
but should be excluded when comparing regular
community districts.

The dataset also cannot explain why a particular
sidewalk shed has remained for a long time or
how it affects pedestrian experiences.

All findings may change as the daily source data
is updated.
