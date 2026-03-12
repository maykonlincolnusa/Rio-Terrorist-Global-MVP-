"""Run the MVP pipeline: clean data, insert into DB, seed graph."""

import logging
import sys
from pathlib import Path

from sqlalchemy import create_engine

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.config import load_settings
from src.ingestion.ingest_incidents import insert_incidents
from src.processing.clean_data import clean_incidents, normalize_locations
from src.graph.build_graph import build_graph


LOGGER = logging.getLogger("rtg.pipeline")


def run_pipeline() -> None:
    """Execute the minimal MVP pipeline in a safe order."""

    # TODO: enforce anonymization and access control for real data.
    settings = load_settings()
    LOGGER.info("Starting pipeline: cleaning raw data.")
    cleaned_df = clean_incidents()
    LOGGER.info("Normalizing locations.")
    normalize_locations(cleaned_df)

    LOGGER.info("Inserting incidents into Postgres.")
    engine = create_engine(settings.postgres_uri)
    insert_incidents(cleaned_df, engine, dry_run=False)

    LOGGER.info("Seeding Neo4j graph.")
    build_graph()
    LOGGER.info("Pipeline completed.")


def main() -> None:
    """CLI entry point for running the pipeline."""

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    run_pipeline()


if __name__ == "__main__":
    main()
