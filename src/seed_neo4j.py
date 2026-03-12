"""Semeia dados ficticios de exemplo no Neo4j."""

import logging

from neo4j import GraphDatabase

from src.config import load_settings


LOGGER = logging.getLogger("rtg.seed")


def seed_graph() -> None:
    """Cria nos e relacionamentos basicos com IDs ficticios."""

    # TODO: garantir anonimizacao e controle de acesso antes de dados reais.
    settings = load_settings()
    driver = GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )

    sample_nodes = [
        {"person_id": "P-100", "event_id": "E-200", "loc_id": "L-300"},
        {"person_id": "P-101", "event_id": "E-201", "loc_id": "L-301"},
    ]

    cypher = """
    MERGE (p:Person {id: $person_id})
      ON CREATE SET p.anon_name = "anonimo"
    MERGE (e:Event {id: $event_id, type: "ficticio"})
    MERGE (l:Location {id: $loc_id})
    MERGE (p)-[:ASSOCIATED_WITH]->(e)
    MERGE (e)-[:OCCURRED_AT]->(l)
    """

    with driver.session() as session:
        for row in sample_nodes:
            session.run(cypher, row)

    driver.close()
    LOGGER.info("Grafo de exemplo semeado com %s relacoes.", len(sample_nodes))


def main() -> None:
    """Entry-point CLI para semear o Neo4j."""

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    seed_graph()


if __name__ == "__main__":
    main()
