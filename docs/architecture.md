
# Architecture Note

**Project:** NYC Active Sidewalk Shed Explorer

## System architecture

```mermaid
flowchart TD
    A[NYC DOB Active Sidewalk Shed CSV]
    B[GitHub Actions - Daily Pipeline]
    C[Extract and Clean]
    D{Data Validation}
    E[Stop - No Publication]
    F[Transform - Six Tables]
    G[(MotherDuck)]
    H[User Question - Streamlit]
    I[Gemini - Generate SQL]
    J[SQL Guardrails]
    K[Gemini - Explain Results]
    L[Answer + Chart or Map + SQL + Rows]

    A --> B --> C --> D
    D -->|Fail| E
    D -->|Pass| F --> G
    H --> I --> J --> G
    G --> K --> L
```

## Three design decisions and trade-offs

**1. Using the official active permit dataset**

I replaced the previous historical permit data
with the NYC DOB Active Sidewalk Shed Permits
dataset. It covers all five boroughs and includes
official permit age and geographic coordinates.

This makes age comparisons and mapping easier.
However, the dataset only represents a current
snapshot and cannot show the complete history
of sidewalk sheds.

**2. Validation before publication**

I added seven data quality checks covering
required fields, unique identifiers, dates,
geographic coverage, coordinates, data freshness,
and shed length.

The pipeline stops if any validation check fails.
This protects previously published data, but
users may temporarily see an older snapshot.

In an intentional failure test, the pipeline
returned exit code 1 without publishing data.
The MotherDuck record counts and last successful
refresh time remained unchanged.

**3. Natural-language access with SQL guardrails**

I used Gemini, a data dictionary, and Streamlit
to allow users to explore the data without
writing SQL themselves.

The app displays the generated SQL and returned
rows so users can check the results.

Regular queries are limited to 200 rows, while
maps can display up to 2,000 records.

This improves accessibility and transparency,
but AI-generated SQL may still contain errors.

All seven guardrail test cases and both row
limit tests passed. These checks reduce risk
but do not provide complete database access
control.

## Limitations

The dataset counts active permit jobs rather
than individual physical sidewalk sheds.

Permit age does not independently confirm
actual installation duration.

The current snapshot cannot show historical
changes or explain why a shed remains in place.

AI answers may be inaccurate, and the written
explanation is based on up to the first 50
returned rows.

## What leaves my control

The processed public dataset is stored in
MotherDuck.

When users ask questions, their questions, the data dictionary, database schema, and project instructions are sent to Google's Gemini API to generate SQL. The query results are also partially sent to Gemini to generate written explanations.

This is acceptable for my project because the original dataset is publicly available. However, users should avoid entering personal or sensitive information.

## AI Assistance Statement

I used ChatGPT as an assistant throughout the development of this project, mainly for code generation, debugging, and technical guidance.

I tested the code by running it, verified the query results in MotherDuck, and evaluated the application's performance through repeated testing.

AI-generated suggestions and code were reviewed, modified, and tested before being included in the final project.
