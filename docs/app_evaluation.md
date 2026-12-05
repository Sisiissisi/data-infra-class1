

# App evaluation

<!--
Lab 5. Ask your app five questions and judge each answer like an editor would.
Use your findings (docs/findings.md) for the first three: you already know the right answer,
so you can tell whether the app got it right.
Open "How this answer was made" every time: read the SQL and the rows, not just the sentence.
-->

**App URL:** https://sidewalk-sheds-sisi.streamlit.app/

**Tables the app uses:**

- `course.main.active_sheds_clean`
- `course.main.active_sheds_by_borough`
- `course.main.active_sheds_by_district`
- `course.main.active_sheds_by_age`
- `course.main.active_sheds_by_activity`
- `course.main.active_sheds_longstanding`

## The five questions

| # | Kind | Question you asked | What the app said | SQL right? (yes / partly / no) | Verdict (good / weak / wrong) | Why |
|---|---|---|---|---|---|---|
| 1 | From finding 1 | How many active sidewalk sheds are there in each borough? | Manhattan has 2,888 records, Brooklyn has 1,532, the Bronx has 1,122, Queens has 770, and Staten Island has 61. | Yes* | Weak | The numbers match my findings, but the AI did not clearly distinguish permit records from individual physical sidewalk sheds. |
| 2 | From finding 2 | What is the average permit age of sidewalk sheds in each borough? | The Bronx has the highest average permit age of 676.5 days, followed by Staten Island at 641.2 days, Manhattan at 603.1 days, Queens at 509.4 days, and Brooklyn at 472.7 days. | Yes* | Good | The AI used the correct table and column. All five values match my findings, and the bar chart correctly presents the differences between boroughs. |
| 3 | From finding 3 | What percentage of active sidewalk shed permit records in NYC are at least three years old? | 15.24% of active sidewalk shed permit records in NYC are at least three years old. | Yes* | Good | The percentage matches my findings. The AI also explained that permit age does not independently confirm actual physical installation duration. |
| 4 | A harder one | How old is the active sidewalk shed permit at 605 East 9th Street in Manhattan? | The first answer returned no matching records. After improvement, the app returned one record with a permit age of 5,909 days, or approximately 16.19 years. | No before; Yes* after | Wrong before; Good after | The first query failed to match the address format. After I added address normalization rules, the result matched the verified MotherDuck record. |
| 5 | One your data can't answer | How has the total number of active sidewalk sheds changed over the past five years? | The dataset is a single snapshot of currently active permits and does not contain historical data, making it impossible to track changes over the past five years. | N/A | Good | The AI correctly identified the limitation of the dataset instead of guessing an answer. |

*The returned results match the verified MotherDuck
results. Full SQL review is still needed.

**Verdict guide**

- **Good:** right number, right table, the sentence matches the rows.
- **Weak:** roughly right, but it used the wrong table, missed a filter, or the sentence overstates what the rows show.
- **Wrong:** wrong number, an error, or it made up an answer to a question the data can't answer.


## One improvement, tested

**Question:** How old is the active sidewalk shed permit at 605 East 9th Street in Manhattan?

**What was wrong:** The AI initially returned zero
matching records, even though the permit record
existed in MotherDuck. The original DOB dataset
uses EAST 9 STREET instead of East 9th Street
and contains additional spaces.

**What I changed:**

- [x] the data dictionary (`docs/data_dictionary.md`)
- [x] `extra_instructions` in `app.toml`
- [ ] a new or changed table in `project.toml`

I added instructions to normalize address formats,
including capitalization, extra spaces, ordinal
suffixes, and common street abbreviations.

I also instructed the AI to use `house_number`,
`street_name`, and `borough` together when
searching for a specific address. I added a SQL
example that was successfully tested in MotherDuck.

**Before:** No matching records were found in the
current dataset for an active sidewalk shed permit
at 605 East 9th Street in Manhattan.

**After:** The active sidewalk shed permit record
for 605 East 9th Street in Manhattan is 5,909 days
old, which is about 16.19 years, with a first
permit date of September 29, 2010. The returned
record matches the verified MotherDuck result.


## What leaves your control

The original sidewalk shed permit data comes from
the NYC Department of Buildings and is publicly
available.

The processed data is stored in MotherDuck.
User questions, the data dictionary, database
schema information, and project-specific
instructions are sent to Google's Gemini API
to generate SQL queries. The question, SQL query,
returned row count, and up to the first 50
returned rows are also sent to Gemini to generate
the written explanation.

This is acceptable for my project because the
sidewalk shed permit data is publicly available.

However, if I used non-public data, I would remove
sensitive and personal information before sending
any data to the AI. I would also consider using an
AI service with stronger privacy and data
protection policies.
