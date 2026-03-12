"""API FastAPI minimal para healthcheck e endpoints de teste."""

from typing import List

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Rio-Terrorist-Global", version="0.1.0")


class GraphQuery(BaseModel):
    """Payload de consulta ao grafo (placeholder)."""

    query: str


@app.get("/health")
def health() -> dict:
    """Healthcheck basico."""

    return {"status": "ok"}


@app.get("/incidents")
def list_incidents() -> List[dict]:
    """Retorna lista simulada de incidentes (placeholder)."""

    # TODO: conectar ao Postgres com controle de acesso e auditoria.
    return [
        {"id": "INC-001", "type": "theft", "lat": -22.9100, "lon": -43.2000},
        {"id": "INC-002", "type": "robbery", "lat": -22.9150, "lon": -43.2100},
    ]


@app.post("/graph-query")
def graph_query(payload: GraphQuery) -> dict:
    """Endpoint stub para consultas de grafo."""

    # TODO: validar consultas e registrar logs de acesso.
    return {"status": "not_implemented", "query": payload.query}
