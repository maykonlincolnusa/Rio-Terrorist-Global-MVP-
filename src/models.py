"""Modelos de dados (Pydantic) para entidades principais."""

from typing import List, Optional
from pydantic import BaseModel, Field


class Location(BaseModel):
    """Representa um ponto geografico simplificado."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    lat: float
    lon: float
    tags: List[str] = []


class Person(BaseModel):
    """Entidade pessoa com identificacao anonima."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    anon_name: Optional[str] = None
    tags: List[str] = []


class Organization(BaseModel):
    """Entidade organizacao com identificacao anonima."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    name: Optional[str] = None
    tags: List[str] = []


class Company(BaseModel):
    """Entidade empresa com identificacao anonima."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    name: Optional[str] = None
    tags: List[str] = []


class Vehicle(BaseModel):
    """Entidade veiculo com identificacao anonima."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    vehicle_type: Optional[str] = None
    tags: List[str] = []


class Event(BaseModel):
    """Evento relacionado a incidentes ou dinamicas territoriais."""

    id: str = Field(..., description="Identificador sintetico ou anonimo")
    event_type: str
    date: str
    location_id: Optional[str] = None
    tags: List[str] = []
