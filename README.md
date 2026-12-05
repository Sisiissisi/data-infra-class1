# Data Infrastructure and Management in Context of AI

Columbia GSAPP · Fall 2026 · Tuesdays 5:30–7:30 PM

This repo is your workspace for the whole course. Each session adds one layer to it: by the end it holds a scheduled pipeline, a cloud database and a deployed AI app.

---

## First-time setup (about 10 minutes)

You need a GitHub account first. If you haven't already, also apply for the free [GitHub Student Developer Pack](https://education.github.com/pack) with your Columbia email. It raises your free Codespaces hours.

**1. Make your own copy of this repo**

- At the top of this page, click the green **Use this template** button → **Create a new repository**.
- **Owner:** your GitHub account. **Name:** something like `data-infra-project`.
- Choose **Public**. (Course data is public, and public repos get unlimited free GitHub Actions minutes, which you'll use in Session 4. Never put API keys or private data in it.)
- Click **Create repository**.

**2. Open it in a Codespace**

- In *your new repo* (not the course template), click the green **Code** button → **Codespaces** tab → **Create codespace on main**.
- A coding environment opens in your browser. The first launch takes 2–4 minutes while it installs the course libraries. Wait until the terminal at the bottom stops scrolling.

**3. Check that everything works**

In the terminal at the bottom of the screen, type:

```
python check_setup.py
```

You should see `Your workspace is ready.` If not, see *Troubleshooting* below.

**4. Start Lab 1**

Open `notebooks/lab1_first_query.ipynb` from the file list on the left and follow the instructions inside.

---

## What's in this repo

| Path | What it is |
|---|---|
| `notebooks/` | Lab notebooks, starting with `lab1_first_query.ipynb` |
| `labs/` | Written parts of each lab, such as the Lab 1 lifecycle map |
| `data/` | Sample datasets (see `data/README.md`) |
| `requirements.txt` | The Python libraries the course uses |
| `.devcontainer/` | Settings that tell Codespaces how to build your workspace. You don't need to edit this |
| `check_setup.py` | Confirms your workspace is ready |

---

## Saving your work

Changes in a Codespace are **not on GitHub until you commit and push.**

1. Click the **Source Control** icon in the left sidebar (it looks like a branch).
2. Type a short message, such as `Lab 1 done`.
3. Click **Commit**, then **Sync Changes**.

---

## Making your free hours last

A free account includes 120 core-hours a month (180 with the Student Pack). This workspace uses a 2-core machine, so that's **60 hours** of use (90 with the Pack). That's plenty for this course if you:

- **Stop your Codespace when you finish:** click **Codespaces** in the bottom-left corner → **Stop Current Codespace**. (It also stops on its own after 30 minutes idle.)
- **Reuse one Codespace.** Reopen it from [github.com/codespaces](https://github.com/codespaces) instead of creating a new one each time.
- **Delete old Codespaces** you no longer need at [github.com/codespaces](https://github.com/codespaces).

---

## Keeping secrets safe

Starting in Session 3 you'll use API keys (MotherDuck, Gemini). **Never paste a key into a notebook, a file you commit, or an AI tool.** We'll store them as Codespaces secrets, GitHub Actions secrets and Streamlit secrets. `.gitignore` already blocks `.env` and `.streamlit/secrets.toml` from being committed.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `check_setup.py` says a library is missing | Run `pip install --user -r requirements.txt` in the terminal, then try again |
| The notebook asks you to **Select Kernel** | Choose **Python Environments** → the Python 3.12 option |
| A cell shows `[*]` and never finishes | Click **Restart** at the top of the notebook, then run the cells again from the top |
| "You've used all your Codespaces hours" | Use [Google Colab](https://colab.research.google.com) as a backup and tell the instructor |
| Can't find your Codespace | It's listed at [github.com/codespaces](https://github.com/codespaces) |


# NYC Active Sidewalk Shed Explorer

## About the project

This project explores the spatial distribution,
permit age, and long-standing sidewalk shed
permits across all five NYC boroughs.

It allows residents, planners, and other
interested users to explore public sidewalk
shed permit data through natural-language
questions, charts, and interactive maps.

## Live application

https://sidewalk-sheds-sisi.streamlit.app/

## Data source

NYC Department of Buildings (DOB):
Active Sidewalk Shed Permits.

Official website:
https://www.nyc.gov/assets/buildings/html/sidewalk-shed-map.html

CSV source:
https://nycdob.github.io/ActiveShedPermits/data/Active_Sheds2.csv

The dataset represents the latest available
snapshot of active sidewalk shed permit jobs
across New York City.

## Research questions

- How are active sidewalk shed permits
  distributed across NYC?
- How does permit age vary across boroughs
  and community districts?
- How common are long-standing permits?
- Where are the oldest active permits located?
- How does permit age differ between
  construction activities?

## Data infrastructure

The project uses:

- Python for data extraction and processing.
- DuckDB for validation and transformation.
- MotherDuck for cloud database storage.
- GitHub Actions for scheduled data updates.
- Gemini for natural-language SQL generation.
- Streamlit for the user interface.
- Altair and PyDeck for charts and maps.

## Published tables

All tables are stored in `course.main`.

| Table | Description |
|---|---|
| active_sheds_clean | Clean active permit records |
| active_sheds_by_borough | Borough-level statistics |
| active_sheds_by_district | Community district statistics |
| active_sheds_by_age | Permit age distribution |
| active_sheds_by_activity | Statistics by construction activity |
| active_sheds_longstanding | Active permits aged at least 1095 days |

## Data validation

The pipeline includes seven project-specific
validation checks and a built-in nonempty
data check.

If any validation check fails, the pipeline
stops before publishing data.

An intentional failure test confirmed that
the previously published data remained unchanged.

## Example questions

- How many active sidewalk sheds are there
  in each borough?
- What is the average permit age of sidewalk
  sheds in each borough?
- What percentage of active sidewalk shed
  permits are at least three years old?
- Where are the ten oldest active sidewalk
  shed permits in NYC?
- Do Local Law 11 permits have longer
  permit ages?

## Documentation

- [Data Dictionary](docs/data_dictionary.md)
- [Findings](docs/findings.md)
- [App Evaluation](docs/app_evaluation.md)
- [Architecture Note](docs/architecture.md)

## Run locally

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

Configure the following secrets:

- MOTHERDUCK_TOKEN
- GEMINI_API_KEY

Run the data pipeline:

```bash
python pipeline.py
```

Launch the application:

```bash
streamlit run app.py
```

## Limitations

The dataset counts active permit jobs rather
than individual physical sidewalk sheds.

Permit age does not independently confirm
actual physical installation duration.

The current snapshot cannot show the complete
history of sidewalk sheds or historical changes
in their total number.

AI-generated answers may contain errors.
Users should review the SQL and returned rows
before trusting the results.
