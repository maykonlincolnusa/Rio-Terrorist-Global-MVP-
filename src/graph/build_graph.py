"""Build a small synthetic knowledge graph in Neo4j for the MVP."""

import logging

from neo4j import GraphDatabase

from src.config import load_settings


LOGGER = logging.getLogger("rtg.graph")


def build_graph() -> None:
    """Create sample nodes and relationships using fictitious IDs."""

    # TODO: ensure anonymization and access control before real data.
    settings = load_settings()
    driver = GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )

    sample_rows = [
        {
            "person_id": "P-0001",
            "event_id": "E-1001",
            "location_id": "L-2001",
            "org_id": "O-3001",
        },
        {
            "person_id": "P-0002",
            "event_id": "E-1002",
            "location_id": "L-2002",
            "org_id": "O-3002",
        },
    ]

    cypher = """
    MERGE (p:Person {id: $person_id})
      ON CREATE SET p.anon_name = "anon"
    MERGE (e:Event {id: $event_id, type: "synthetic"})
    MERGE (l:Location {id: $location_id})
    MERGE (o:Organization {id: $org_id})
    MERGE (p)-[:ASSOCIATED_WITH]->(e)
    MERGE (e)-[:OCCURRED_AT]->(l)
    MERGE (p)-[:AFFILIATED_WITH]->(o)
    """

    with driver.session() as session:
        for row in sample_rows:
            session.run(cypher, row)

    driver.close()
    LOGGER.info("Seeded Neo4j with %s sample relationships.", len(sample_rows))


def main() -> None:
    """CLI entry point for graph creation."""

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    build_graph()


if __name__ == "__main__":
    main()
