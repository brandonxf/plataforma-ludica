"""Esquemas de entrada y salida de la API."""

from pydantic import BaseModel, Field, model_validator


class PreguntaDatos(BaseModel):
    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @model_validator(mode="after")
    def respuesta_entre_las_opciones(self):
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadDatos(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaDatos] = Field(min_length=5)


class PreguntaRespuesta(PreguntaDatos):
    id: int


class ActividadRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaRespuesta]
