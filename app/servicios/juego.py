"""Reglas de la partida: lo que no debe decidir el navegador."""

from sqlmodel import Session

from app.modelos import Actividad, Intento, Pregunta
from app.servicios import actividades


def actividad_para_jugar(sesion: Session, actividad_id: int) -> dict | None:
    actividad = actividades.consultar(sesion, actividad_id)
    if not actividad:
        return None
    preguntas = [
        {"id": p["id"], "enunciado": p["enunciado"], "opciones": p["opciones"]}
        for p in actividad["preguntas"]
    ]
    return {**actividad, "preguntas": preguntas}


def revisar(sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str) -> dict | None:
    pregunta = sesion.get(Pregunta, pregunta_id)
    if not pregunta or pregunta.actividad_id != actividad_id:
        return None
    return {
        "correcta": respuesta == pregunta.respuesta_correcta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(sesion: Session, nino_id: int, datos: dict) -> Intento | None:
    if not sesion.get(Actividad, datos["actividad_id"]):
        return None
    intento = Intento(nino_id=nino_id, **datos)
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return intento


def porcentaje(aciertos: int, total: int) -> int:
    return round(aciertos * 100 / total)
