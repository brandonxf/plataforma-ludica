"""Reporte de progreso por niño."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def reporte(sesion: Session, alias: str | None = None) -> list[dict]:
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    filas = []
    for nino in ninos:
        if alias and alias.lower() not in nino.alias.lower():
            continue
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len({i.actividad_id for i in intentos}),
                "tiempo_juego_segundos": sum(i.duracion_segundos for i in intentos),
            }
        )
    return filas
