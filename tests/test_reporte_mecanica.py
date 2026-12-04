"""Extra 1: la mecánica en el reporte del docente."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Nino
from app.servicios.docentes import crear_docente


@pytest.fixture
def cliente():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        clase = Clase(nombre="Clase", codigo="ABC123")
        sesion.add(clase)
        sesion.flush()
        nino = Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id)
        actividad = Actividad(titulo="Sumas", orden=1)
        sesion.add(nino)
        sesion.add(actividad)
        sesion.flush()
        sesion.add(
            Intento(
                nino_id=nino.id,
                actividad_id=actividad.id,
                aciertos=4,
                total=5,
                duracion_segundos=90,
            )
        )
        sesion.commit()
        crear_docente(sesion, "docente", "clave-de-prueba-123")
        app.dependency_overrides[obtener_sesion] = lambda: sesion
        cliente = TestClient(app)
        yield cliente
        app.dependency_overrides.clear()


def ingresar(cliente):
    datos = {"usuario": "docente", "contrasena": "clave-de-prueba-123"}
    assert cliente.post("/api/docente/ingreso", json=datos).status_code == 200


def test_el_reporte_muestra_el_mejor_porcentaje_por_nivel(cliente):
    ingresar(cliente)
    assert "Nivel 1: 80 %" in cliente.get("/docente/reporte").text
