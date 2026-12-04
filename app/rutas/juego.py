"""API de la pantalla de juego."""

from datetime import datetime

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, model_validator

from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import juego as servicio
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Juego"])


class PreguntaJuego(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuego(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuego]


class Respuesta(BaseModel):
    pregunta_id: int
    respuesta: str


class Revision(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoDatos(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def aciertos_posibles(self):
        if self.aciertos > self.total:
            raise ValueError("No puede haber más aciertos que preguntas")
        return self


class IntentoGuardado(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: int
    fecha: datetime


@router.get("/actividades/{actividad_id}/jugar", response_model=ActividadJuego)
def jugar(actividad_id: int, sesion: SesionDep, nino: NinoActual):
    actividad = servicio.actividad_para_jugar(sesion, actividad_id)
    if not actividad:
        raise HTTPException(404, "La actividad no existe")
    return actividad


@router.post("/actividades/{actividad_id}/respuestas", response_model=Revision)
def responder(actividad_id: int, datos: Respuesta, sesion: SesionDep, nino: NinoActual):
    revision = servicio.revisar(sesion, actividad_id, datos.pregunta_id, datos.respuesta)
    if not revision:
        raise HTTPException(404, "La pregunta no es de esta actividad")
    return revision


@router.post("/intentos", response_model=IntentoGuardado, status_code=201)
def registrar(datos: IntentoDatos, sesion: SesionDep, nino: NinoActual):
    intento = servicio.registrar_intento(sesion, nino.id, datos.model_dump())
    if not intento:
        raise HTTPException(404, "La actividad no existe")
    mecanica.al_registrar_intento(sesion, nino.id)
    porcentaje = servicio.porcentaje(intento.aciertos, intento.total)
    return {**intento.model_dump(), "porcentaje": porcentaje}


@router.get("/progreso")
def progreso(sesion: SesionDep, nino: NinoActual) -> dict:
    return mecanica.progreso(sesion, nino.id)
