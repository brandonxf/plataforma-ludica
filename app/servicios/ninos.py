"""Entrada del niño: clase, alias y avatar."""

from typing import Literal, get_args

from sqlmodel import Session, select

from app.modelos import Clase, Nino

Avatar = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]
AVATARES = get_args(Avatar)


def ninos_de_la_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo.upper())).first()
    if not clase:
        return None
    consulta = select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    return list(sesion.exec(consulta).all())


def ingresar(sesion: Session, codigo: str, nino_id: int, avatar: str) -> Nino | None:
    """Guarda el avatar si el niño pertenece a la clase del código."""
    nino = next((n for n in ninos_de_la_clase(sesion, codigo) or [] if n.id == nino_id), None)
    if not nino:
        return None
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
