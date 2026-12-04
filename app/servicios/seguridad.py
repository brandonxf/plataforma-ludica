"""Hash de contraseñas con PBKDF2-SHA256 de la biblioteca estándar."""

import hashlib
import hmac
import secrets

ITERACIONES = 600_000


def _derivar(contrasena: str, sal: bytes, iteraciones: int) -> str:
    return hashlib.pbkdf2_hmac("sha256", contrasena.encode(), sal, iteraciones).hex()


def generar_hash(contrasena: str) -> str:
    sal = secrets.token_bytes(16)
    return f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${_derivar(contrasena, sal, ITERACIONES)}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    _, iteraciones, sal, esperado = hash_guardado.split("$")
    calculado = _derivar(contrasena, bytes.fromhex(sal), int(iteraciones))
    return hmac.compare_digest(calculado, esperado)
