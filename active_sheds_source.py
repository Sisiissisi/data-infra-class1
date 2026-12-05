
"""CSV adapter for DOB's Active Sidewalk Shed Permits export."""

from pathlib import Path
from io import BytesIO
import pandas as pd
import requests


# Rename original CSV columns to SQL-friendly names.

FIELDS = {
    "Job Number": "job_number",
    "Borough Name": "borough",
    "BIN Number": "bin",
    "Community Board": "community_board",
    "First Permit Date": "first_permit_date",
    "Current Date": "snapshot_date",
    "Permit Expiration Date": "permit_expiration_date",
    "Age": "age_days",
    "Sidewalk Shed/Linear Feet": "linear_feet",
    "Latitude Point": "latitude",
    "Longitude Point": "longitude",
    "House Number": "house_number",
    "Street Name": "street_name",
    "Source": "source_system",
    "activity": "activity",
    "Commercial": "commercial",
    "Current Job Status": "job_status",
}


def extract_active_sheds_csv(src):

    # 1. Read the CSV from a remote URL or local file.

    url = src["url"]

    if url.startswith(("https://", "http://")):
        r = requests.get(url, timeout=(15, 90))
        r.raise_for_status()

        data = pd.read_csv(
            BytesIO(r.content),
            dtype=str,
            encoding="utf-8-sig"
        )

    else:
        data = pd.read_csv(
            Path(url),
            dtype=str,
            encoding="utf-8-sig"
        )

    # 2. Check that all required columns exist.

    missing = set(FIELDS) - set(data.columns)

    if missing:
        raise ValueError(
            f"Missing CSV columns: {sorted(missing)}"
        )

    # 3. Select and rename columns.

    df = data[list(FIELDS)].rename(
        columns=FIELDS
    ).copy()

    # 4. Remove unnecessary spaces.

    for c in df.columns:
        df[c] = df[c].str.strip().replace("", None)

    # 5. Reject empty datasets.

    if df.empty:
        raise ValueError("Empty source CSV")

    # 6. Convert date columns.

    for c in (
        "first_permit_date",
        "snapshot_date",
        "permit_expiration_date"
    ):
        df[c] = pd.to_datetime(
            df[c],
            format="%m/%d/%Y",
            errors="coerce"
        )

    # 7. Convert numerical columns.

    for c in (
        "age_days",
        "linear_feet",
        "latitude",
        "longitude"
    ):
        df[c] = pd.to_numeric(
            df[c],
            errors="coerce"
        )

    # 8. Return records from all five NYC boroughs.

    return df.reset_index(drop=True)
