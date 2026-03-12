"""Territorial analysis utilities for the MVP analytics layer."""

from typing import Dict
import pandas as pd


def calculate_hotspots(df: pd.DataFrame) -> pd.DataFrame:
    """Compute simple hotspots by coarse region buckets."""

    data = df.copy()
    data["region"] = (
        data["latitude"].round(1).astype(str)
        + "_"
        + data["longitude"].round(1).astype(str)
    )
    hotspots = (
        data.groupby("region")
        .size()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
    )
    return hotspots


def group_incidents_by_hour(df: pd.DataFrame) -> pd.DataFrame:
    """Group incidents by hour of day."""

    data = df.copy()
    data["hour"] = pd.to_datetime(data["datetime"], errors="coerce").dt.hour
    grouped = data.groupby("hour").size().reset_index(name="count")
    return grouped


def basic_metrics(df: pd.DataFrame) -> Dict[str, object]:
    """Return basic metrics for reporting."""

    total = len(df)
    categories = df["category"].value_counts().to_dict()
    return {"total_incidents": total, "categories": categories}
