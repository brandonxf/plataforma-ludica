"""Un botón con el atributo hidden no se muestra."""

from fastapi.testclient import TestClient

from app.main import app


def test_los_botones_ocultos_no_se_muestran():
    css = TestClient(app).get("/static/estilos.css").text
    assert ".boton[hidden] { display: none; }" in css
