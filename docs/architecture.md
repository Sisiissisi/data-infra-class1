

# Architecture note

**Project:** NYC Active Sidewalk Shed Explorer

**App:** https://sidewalk-sheds-sisi.streamlit.app/

**Repo:** https://github.com/Sisiissisi/data-infra-class1

**Who it's for and what it answers:**
Residents, urban planners, and community boards who want to understand where active sidewalk shed permits are located in NYC and how long they have been active, without knowing SQL.

## The system

```
[ Source: NYC DOB Active Sidewalk Shed Permits CSV ]
        │  pulled daily at 11:17 UTC by GitHub Actions
        │  (pipeline.py + project.toml + active_sheds_source.py)
        ▼
[ Checks: 8 rules ]── any fail ──► run stops, red X,
        │                         nothing published
        │  all pass
        ▼
[ MotherDuck: 6 tables ]
        │  Clean: active_sheds_clean
        │  Analysis: by borough, district, age,
        │  activity, and long-standing permits
        ▼
[ Streamlit app ] ◄──► [ Gemini writes SQL using
        │                docs/data_dictionary.md ]
        │
        │  SQL guardrails check queries before execution
        │  MotherDuck executes SQL
        │  Gemini explains returned results
        ▼
[ Answer + SQL + returned rows + charts/maps ]

Example question:
"Which building has the longest-standing sidewalk
shed in NYC? Show its location on a map."
```

## Three decisions and their tradeoffs

| **Decision** | **What I chose** | **What I didn't choose** | **The tradeoff: what I gained, what I gave up** |
| --- | --- | --- | --- |
| 1. Data source | The official DOB active sidewalk shed CSV dataset covering all five boroughs. | The DOB NOW approved-permits API with historical permit and renewal records. | I gained direct access to reported permit age and geographic coordinates, but gave up complete historical renewal analysis. |
| 2. Data validation | Run eight validation checks before publishing, including freshness, uniqueness, completeness, and coordinate quality. | Publish every downloaded dataset without checking its quality. | I reduced the risk of publishing invalid data, but a failed update means users continue to see the previous snapshot. |
| 3. AI-based data access | Use Gemini to generate SQL, apply SQL guardrails, and display the SQL and returned rows. | A traditional dashboard with predefined queries and filters. | Users can ask more flexible questions without knowing SQL, but AI may misunderstand questions, and the app depends on external services. |

## What it handles well, and what it can't do

**Handles well:** Comparing reported permit ages and mapping long-standing active sidewalk shed permit records.

Example question: "Which building has the longest-standing sidewalk shed in NYC? Show its location on a map."

**Known limits:**

1. The dataset represents the latest available snapshot of active permits, rather than a complete historical record. It cannot show long-term changes or complete renewal histories.
2. Reported permit age does not independently confirm how long a physical sidewalk shed has been continuously installed.
3. AI-generated SQL may misunderstand ambiguous questions. Map results also depend on available geographic coordinates and query row limits.

## What leaves my control

The processed public dataset is stored in MotherDuck.

User questions, the data dictionary, database schema, and project instructions are sent to Google's Gemini API, along with generated SQL, returned row counts, and up to 50 returned rows for answer generation.

This is acceptable because the project uses public data, but users should avoid entering sensitive information; before using non-public data, I would review external data-sharing practices and restrict the information sent to third-party services.

## AI use

I used ChatGPT as an assistant throughout the development of this project, mainly for code generation, debugging, and technical guidance.

I tested the code by running it, verified the query results in MotherDuck, and evaluated the application's performance through repeated testing.

AI-generated suggestions and code were reviewed, modified, and tested before being included in the final project.
