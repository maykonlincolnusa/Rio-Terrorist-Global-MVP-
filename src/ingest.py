"""Ingestao simples de CSV ficticio para Postgres (mock)."""

import argparse
import logging
from pathlib import Path
from typing import Optional

import pandas as pd
from sqlalchemy import create_engine

from src.config import load_settings


LOGGER = logging.getLogger("rtg.ingest")
REQUIRED_COLUMNS = {"id", "datetime", "lat", "lon", "type", "description"}


def read_csv(file_path: Path) -> pd.DataFrame:
    """Le o CSV de incidentes e retorna um DataFrame."""

    return pd.read_csv(file_path)


def validate_columns(df: pd.DataFrame) -> None:
    """Valida se o CSV contem as colunas obrigatorias."""

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV sem colunas obrigatorias: {sorted(missing)}")


def ingest_csv(
    file_path: Path,
    db_uri: Optional[str] = None,
    engine=None,
    dry_run: bool = False,
) -> int:
    """Carrega o CSV na tabela incidents e retorna o total inserido."""

    # TODO: garantir anonimizacao antes de inserir dados reais.
    df = read_csv(file_path)
    validate_columns(df)
    row_count = len(df)

    if dry_run:
        LOGGER.info("Dry-run: %s linhas validadas, nenhuma inserida.", row_count)
        return row_count

    if engine is None:
        if db_uri is None:
            db_uri = load_settings().postgres_uri
        engine = create_engine(db_uri)

    with engine.begin() as conn:
        df.to_sql("incidents", conn, if_exists="append", index=False)

    LOGGER.info("Inseridas %s linhas em incidents.", row_count)
    return row_count


def main() -> None:
    """Entry-point CLI para ingestao de CSV."""

    parser = argparse.ArgumentParser(description="Ingestao de CSV ficticio")
    parser.add_argument("--file", required=True, help="Caminho do CSV")
    parser.add_argument("--dry-run", action="store_true", help="Somente valida")
    parser.add_argument("--db-uri", default=None, help="Override de DB URI")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    ingest_csv(Path(args.file), db_uri=args.db_uri, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
