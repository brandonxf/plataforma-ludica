"""API de actividades."""

from fastapi import APIRouter, HTTPException, Response

from app.esquemas import ActividadDatos, ActividadRespuesta
from app.rutas.dependencias import DocenteActual, SesionDep
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])
NO_EXISTE = "La actividad no existe"


@router.get("", response_model=list[ActividadRespuesta])
def listar(sesion: SesionDep):
    return servicio.listar(sesion)


@router.post("", response_model=ActividadRespuesta, status_code=201)
def crear(datos: ActividadDatos, sesion: SesionDep, docente: DocenteActual):
    return servicio.crear(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def consultar(actividad_id: int, sesion: SesionDep):
    actividad = servicio.consultar(sesion, actividad_id)
    if not actividad:
        raise HTTPException(404, NO_EXISTE)
    return actividad


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar(
    actividad_id: int, datos: ActividadDatos, sesion: SesionDep, docente: DocenteActual
):
    actividad = servicio.actualizar(sesion, actividad_id, datos)
    if not actividad:
        raise HTTPException(404, NO_EXISTE)
    return actividad


@router.delete("/{actividad_id}", status_code=204)
def eliminar(actividad_id: int, sesion: SesionDep, docente: DocenteActual):
    if not servicio.eliminar(sesion, actividad_id):
        raise HTTPException(404, NO_EXISTE)
    return Response(status_code=204)
