"""Unit tests for incident ingestion."""

from pathlib import Path

from sqlalchemy import create_engine, text

from src.ingestion.ingest_incidents import insert_incidents
from src.processing.clean_data import clean_incidents


def test_ingest_inserts_rows(tmp_path: Path) -> None:
    """Ensure ingestion inserts the expected number of rows."""

    csv_path = tmp_path / "sample.csv"
    csv_path.write_text(
        "datetime,latitude,longitude,category,description\n"
        "2026-01-01T00:00:00,-22.9,-43.2,theft,Test record\n",
        encoding="utf-8",
    )

    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    csv_path.replace(raw_dir / "sample.csv")

    df = clean_incidents(raw_dir=raw_dir, write_output=False)

    engine = create_engine("sqlite:///:memory:")
    insert_incidents(df, engine, dry_run=False)

    with engine.begin() as conn:
        count = conn.execute(text("SELECT COUNT(*) FROM incidents")).scalar_one()

    assert count == 1
