"""Lógica de las actividades y sus preguntas."""

from sqlmodel import Session, select

from app.esquemas import ActividadDatos
from app.modelos import Actividad, Pregunta


def _preguntas(sesion: Session, actividad_id: int) -> list[Pregunta]:
    consulta = select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    return list(sesion.exec(consulta).all())


def _completa(sesion: Session, actividad: Actividad) -> dict:
    preguntas = [p.model_dump() for p in _preguntas(sesion, actividad.id)]
    return {**actividad.model_dump(), "preguntas": preguntas}


def _guardar(sesion: Session, actividad: Actividad, datos: ActividadDatos) -> dict:
    sesion.add(actividad)
    sesion.flush()
    for pregunta in datos.preguntas:
        sesion.add(Pregunta(actividad_id=actividad.id, **pregunta.model_dump()))
    sesion.commit()
    sesion.refresh(actividad)
    return _completa(sesion, actividad)


def listar(sesion: Session) -> list[dict]:
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    return [_completa(sesion, a) for a in actividades]


def consultar(sesion: Session, actividad_id: int) -> dict | None:
    actividad = sesion.get(Actividad, actividad_id)
    return _completa(sesion, actividad) if actividad else None


def crear(sesion: Session, datos: ActividadDatos) -> dict:
    actividad = Actividad(**datos.model_dump(exclude={"preguntas"}))
    return _guardar(sesion, actividad, datos)


def actualizar(sesion: Session, actividad_id: int, datos: ActividadDatos) -> dict | None:
    actividad = sesion.get(Actividad, actividad_id)
    if not actividad:
        return None
    for pregunta in _preguntas(sesion, actividad_id):
        sesion.delete(pregunta)
    actividad.sqlmodel_update(datos.model_dump(exclude={"preguntas"}))
    return _guardar(sesion, actividad, datos)


def eliminar(sesion: Session, actividad_id: int) -> bool:
    actividad = sesion.get(Actividad, actividad_id)
    if not actividad:
        return False
    for pregunta in _preguntas(sesion, actividad_id):
        sesion.delete(pregunta)
    sesion.flush()
    sesion.delete(actividad)
    sesion.commit()
    return True
