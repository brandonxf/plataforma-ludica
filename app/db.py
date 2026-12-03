"""Conexión con la base de datos."""

import os

from sqlmodel import Session, SQLModel, create_engine

from app import modelos  # noqa: F401  (registra las tablas)

URL_BASE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")
argumentos = {"check_same_thread": False} if URL_BASE_DATOS.startswith("sqlite") else {}
motor = create_engine(URL_BASE_DATOS, connect_args=argumentos)


def crear_tablas() -> None:
    SQLModel.metadata.create_all(motor)


def obtener_sesion():
    with Session(motor) as sesion:
        yield sesion
