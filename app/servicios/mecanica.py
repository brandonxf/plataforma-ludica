"""Mecánica Niveles: cada actividad es un nivel según su campo orden."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento

UMBRAL = 80


def niveles_abiertos(sesion: Session, nino_id: int) -> list[int]:
    """El primer nivel está abierto; cada nivel superado abre el siguiente.

    Se revisan todos los intentos, así que un nivel abierto no se vuelve a cerrar.
    """
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    if not actividades:
        return []
    intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino_id)).all()
    superadas = {i.actividad_id for i in intentos if i.aciertos * 100 >= UMBRAL * i.total}
    ordenes = sorted({a.orden for a in actividades})
    abiertos = {ordenes[0]}
    for actividad in actividades:
        posicion = ordenes.index(actividad.orden)
        if actividad.id in superadas and posicion + 1 < len(ordenes):
            abiertos.add(ordenes[posicion + 1])
    return sorted(abiertos)


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Niveles no guarda estado propio: se calcula a partir de los intentos."""


def progreso(sesion: Session, nino_id: int) -> dict:
    return {"niveles_abiertos": niveles_abiertos(sesion, nino_id)}


def mejores_porcentajes(sesion: Session, nino_id: int) -> dict[int, int]:
    """Mejor porcentaje del niño en cada nivel que ha jugado, para el reporte del docente."""
    consulta = (
        select(Actividad.orden, Intento.aciertos, Intento.total)
        .join(Intento, Intento.actividad_id == Actividad.id)
        .where(Intento.nino_id == nino_id)
    )
    mejores: dict[int, int] = {}
    for orden, aciertos, total in sesion.exec(consulta).all():
        mejores[orden] = max(mejores.get(orden, 0), round(aciertos * 100 / total))
    return dict(sorted(mejores.items()))
