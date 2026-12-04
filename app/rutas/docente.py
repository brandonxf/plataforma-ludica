"""API del docente."""

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel

from app.rutas.dependencias import DocenteActual, SesionDep
from app.servicios import docentes as servicio
from app.servicios.reporte import reporte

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


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


@router.get("/reporte", response_model=list[FilaReporte])
def ver_reporte(sesion: SesionDep, docente: DocenteActual, alias: str | None = None):
    return reporte(sesion, alias)
