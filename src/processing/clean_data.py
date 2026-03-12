"""Data cleaning utilities for the processing layer."""

import logging
from pathlib import Path
from typing import Optional

import pandas as pd


LOGGER = logging.getLogger("rtg.processing")
REQUIRED_COLUMNS = {"datetime", "latitude", "longitude", "category", "description"}


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicated incident rows based on core fields."""

    return df.drop_duplicates(
        subset=["datetime", "latitude", "longitude", "category", "description"]
    )


def _standardize(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize columns and basic types for incident data."""

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    df = df.copy()
    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")
    df["category"] = df["category"].astype(str).str.strip().str.lower()
    df["description"] = df["description"].fillna("").astype(str).str.strip()

    if "source" not in df.columns:
        df["source"] = "unknown"

    df = df.dropna(subset=["datetime", "latitude", "longitude", "category"])
    df = df.reset_index(drop=True)

    if "id" not in df.columns:
        df["id"] = [f"INC-{idx + 1:05d}" for idx in range(len(df))]

    return df[[
        "id",
        "datetime",
        "latitude",
        "longitude",
        "category",
        "description",
        "source",
    ]]


def clean_incidents(
    raw_dir: Optional[Path] = None,
    output_dir: Optional[Path] = None,
    raw_df: Optional[pd.DataFrame] = None,
    write_output: bool = True,
) -> pd.DataFrame:
    """Clean incident data and optionally write to data/processed."""

    if raw_df is None:
        if raw_dir is None:
            raw_dir = Path("data/raw")
        csv_files = sorted(Path(raw_dir).glob("*.csv"))
        if not csv_files:
            raise FileNotFoundError(f"No CSV files found in {raw_dir}")
        frames = []
        for file_path in csv_files:
            df = pd.read_csv(file_path)
            if "source" not in df.columns:
                df["source"] = file_path.stem
            frames.append(df)
        raw_df = pd.concat(frames, ignore_index=True)

    cleaned = _standardize(raw_df)
    cleaned = remove_duplicates(cleaned)

    if write_output:
        if output_dir is None:
            output_dir = Path("data/processed")
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "incidents_clean.csv"
        cleaned.to_csv(output_path, index=False)
        LOGGER.info("Wrote cleaned incidents to %s", output_path)

    return cleaned


def normalize_locations(
    incidents_df: pd.DataFrame,
    output_dir: Optional[Path] = None,
    write_output: bool = True,
) -> pd.DataFrame:
    """Create a simple locations table from incident coordinates."""

    locations = incidents_df[["latitude", "longitude"]].drop_duplicates().copy()
    locations = locations.reset_index(drop=True)
    locations["id"] = [f"LOC-{idx + 1:05d}" for idx in range(len(locations))]
    locations["name"] = [f"loc_{idx + 1:05d}" for idx in range(len(locations))]
    locations["region"] = (
        locations["latitude"].round(1).astype(str)
        + "_"
        + locations["longitude"].round(1).astype(str)
    )

    locations = locations[["id", "name", "region", "latitude", "longitude"]]

    if write_output:
        if output_dir is None:
            output_dir = Path("data/processed")
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "locations.csv"
        locations.to_csv(output_path, index=False)
        LOGGER.info("Wrote normalized locations to %s", output_path)

    return locations
