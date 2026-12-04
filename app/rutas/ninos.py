"""API de la entrada del niño."""

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel

from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import ninos as servicio

router = APIRouter(prefix="/api", tags=["Niños"])


class Ingreso(BaseModel):
    codigo: str
    nino_id: int
    avatar: servicio.Avatar


class NinoPublico(BaseModel):
    id: int
    alias: str
    avatar: str


@router.get("/clases/{codigo}/ninos", response_model=list[NinoPublico])
def listar_ninos(codigo: str, sesion: SesionDep):
    ninos = servicio.ninos_de_la_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(404, "La clase no existe")
    return ninos


@router.post("/ingreso", response_model=NinoPublico)
def ingresar(datos: Ingreso, request: Request, sesion: SesionDep):
    nino = servicio.ingresar(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if not nino:
        raise HTTPException(404, "La clase o el niño no existen")
    request.session["nino_id"] = nino.id
    return nino


@router.get("/yo", response_model=NinoPublico)
def yo(nino: NinoActual):
    return nino


@router.post("/salida", status_code=204)
def salir(request: Request):
    request.session.pop("nino_id", None)
    return Response(status_code=204)
