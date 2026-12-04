"""Fecha y hora de Colombia (UTC-5, sin horario de verano)."""

from datetime import datetime, timedelta, timezone

ZONA_COLOMBIA = timezone(timedelta(hours=-5))


def ahora_colombia() -> datetime:
    return datetime.now(ZONA_COLOMBIA).replace(tzinfo=None)
