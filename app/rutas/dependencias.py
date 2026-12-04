"""Dependencias compartidas por las rutas."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_de_la_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    return sesion.get(Nino, nino_id) if nino_id else None


NinoOpcional = Annotated[Nino | None, Depends(nino_de_la_sesion)]


def nino_actual(nino: NinoOpcional) -> Nino:
    if not nino:
        raise HTTPException(401, "Se requiere que el niño haya entrado")
    return nino


NinoActual = Annotated[Nino, Depends(nino_actual)]
