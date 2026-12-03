"""API de actividades."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas import ActividadDatos, ActividadRespuesta
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])
SesionBD = Annotated[Session, Depends(obtener_sesion)]
NO_EXISTE = "La actividad no existe"


@router.get("", response_model=list[ActividadRespuesta])
def listar(sesion: SesionBD):
    return servicio.listar(sesion)


@router.post("", response_model=ActividadRespuesta, status_code=201)
def crear(datos: ActividadDatos, sesion: SesionBD):
    return servicio.crear(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def consultar(actividad_id: int, sesion: SesionBD):
    actividad = servicio.consultar(sesion, actividad_id)
    if not actividad:
        raise HTTPException(404, NO_EXISTE)
    return actividad


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar(actividad_id: int, datos: ActividadDatos, sesion: SesionBD):
    actividad = servicio.actualizar(sesion, actividad_id, datos)
    if not actividad:
        raise HTTPException(404, NO_EXISTE)
    return actividad


@router.delete("/{actividad_id}", status_code=204)
def eliminar(actividad_id: int, sesion: SesionBD):
    if not servicio.eliminar(sesion, actividad_id):
        raise HTTPException(404, NO_EXISTE)
    return Response(status_code=204)
