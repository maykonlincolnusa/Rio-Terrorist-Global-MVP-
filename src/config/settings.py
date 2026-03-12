"""Project settings and environment configuration."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    """Connection settings for local development."""

    postgres_uri: str
    neo4j_uri: str
    neo4j_user: str
    neo4j_password: str


def load_settings() -> Settings:
    """Load settings from environment variables.

    Required variables (with defaults for local dev):
    - POSTGRES_URI
    - NEO4J_URI
    - NEO4J_USER
    - NEO4J_PASSWORD
    """

    return Settings(
        postgres_uri=os.getenv(
            "POSTGRES_URI",
            "postgresql+psycopg2://rtg:rtg@localhost:5432/rtg",
        ),
        neo4j_uri=os.getenv("NEO4J_URI", "bolt://localhost:7687"),
        neo4j_user=os.getenv("NEO4J_USER", "neo4j"),
        neo4j_password=os.getenv("NEO4J_PASSWORD", "neo4j"),
    )
