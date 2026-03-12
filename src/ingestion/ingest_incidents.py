"""Ingest raw incident CSVs into Postgres (MVP, synthetic data only)."""

import argparse
import logging
from pathlib import Path
from typing import Optional

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from src.config import load_settings
from src.processing.clean_data import clean_incidents


LOGGER = logging.getLogger("rtg.ingestion")
REQUIRED_COLUMNS = {"datetime", "latitude", "longitude", "category", "description"}


def load_raw_csvs(raw_path: Path) -> pd.DataFrame:
    """Load one or many CSV files from a raw data path."""

    if raw_path.is_file():
        files = [raw_path]
    else:
        files = sorted(raw_path.glob("*.csv"))

    if not files:
        raise FileNotFoundError(f"No CSV files found in {raw_path}")

    frames = []
    for file_path in files:
        df = pd.read_csv(file_path)
        if "source" not in df.columns:
            df["source"] = file_path.stem
        else:
            df["source"] = df["source"].fillna(file_path.stem)
        frames.append(df)

    return pd.concat(frames, ignore_index=True)


def validate_columns(df: pd.DataFrame) -> None:
    """Validate required columns for the incident schema."""

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")


def insert_incidents(
    df: pd.DataFrame,
    engine: Engine,
    dry_run: bool = False,
) -> int:
    """Insert incidents into Postgres and return number of rows inserted."""

    if dry_run:
        LOGGER.info("Dry-run enabled. Rows validated: %s", len(df))
        return len(df)

    df.to_sql("incidents", engine, if_exists="append", index=False)
    LOGGER.info("Inserted %s rows into incidents.", len(df))
    return len(df)


def ingest_from_raw(
    raw_path: Path,
    db_uri: Optional[str] = None,
    dry_run: bool = False,
) -> int:
    """Load, clean, and insert incidents from raw CSV files."""

    # TODO: ensure anonymization before inserting any real data.
    raw_df = load_raw_csvs(raw_path)
    validate_columns(raw_df)

    cleaned_df = clean_incidents(raw_df=raw_df, write_output=False)

    if db_uri is None:
        db_uri = load_settings().postgres_uri

    engine = create_engine(db_uri)
    return insert_incidents(cleaned_df, engine, dry_run=dry_run)


def main() -> None:
    """CLI entry point for ingestion."""

    parser = argparse.ArgumentParser(description="Ingest raw incident CSVs")
    parser.add_argument("--raw-dir", default="data/raw", help="Raw CSV directory")
    parser.add_argument("--db-uri", default=None, help="Override Postgres URI")
    parser.add_argument("--dry-run", action="store_true", help="Validate only")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    ingest_from_raw(Path(args.raw_dir), db_uri=args.db_uri, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
