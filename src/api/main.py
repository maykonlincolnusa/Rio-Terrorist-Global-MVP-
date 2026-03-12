"""FastAPI entry point for MVP read-only endpoints."""

from pathlib import Path
from typing import List

import pandas as pd
from fastapi import FastAPI

from src.analytics.territorial_analysis import calculate_hotspots


app = FastAPI(title="Rio-Terrorist-Global", version="0.1.0")
DATA_PATH = Path("data/processed/incidents_clean.csv")


def _load_incidents() -> pd.DataFrame:
    """Load processed incidents from disk (synthetic data only)."""

    if not DATA_PATH.exists():
        return pd.DataFrame(
            columns=[
                "id",
                "datetime",
                "latitude",
                "longitude",
                "category",
                "description",
                "source",
            ]
        )
    return pd.read_csv(DATA_PATH)


@app.get("/health")
def health() -> dict:
    """Basic healthcheck endpoint."""

    return {"status": "ok"}


@app.get("/incidents")
def list_incidents(limit: int = 100) -> List[dict]:
    """Return a limited list of incidents from processed data."""

    df = _load_incidents().head(limit)
    return df.to_dict(orient="records")


@app.get("/analytics/hotspots")
def hotspots() -> List[dict]:
    """Return simple hotspot counts by region bucket."""

    df = _load_incidents()
    if df.empty:
        return []
    hotspots_df = calculate_hotspots(df)
    return hotspots_df.to_dict(orient="records")
