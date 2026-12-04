"""API del docente."""

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel

from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio

router = APIRouter(prefix="/api", tags=["Docente"])


class Credenciales(BaseModel):
    usuario: str
    contrasena: str


class DocentePublico(BaseModel):
    usuario: str


@router.post("/docente/ingreso", response_model=DocentePublico)
def ingresar(datos: Credenciales, request: Request, sesion: SesionDep):
    docente = servicio.autenticar(sesion, datos.usuario, datos.contrasena)
    if not docente:
        raise HTTPException(401, "Usuario o contraseña incorrectos")
    request.session["docente_id"] = docente.id
    return docente


@router.post("/docente/salida", status_code=204)
def salir(request: Request):
    request.session.pop("docente_id", None)
    return Response(status_code=204)
