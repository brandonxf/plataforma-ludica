"""Contenido inicial del curso de Matemáticas. Todos los datos son ficticios."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

NINOS = [("Colibrí Veloz", "colibri"), ("Tortuga Sabia", "tortuga"), ("Delfín Azul", "delfin")]

# (título, descripción, [(enunciado, opciones, respuesta correcta)])
ACTIVIDADES = [
    ("Sumas y restas", "Suma, resta y encuentra el número que falta.", [
        ("¿Cuánto es 8 + 5?", ["12", "13", "14"], "13"),
        ("¿Cuánto es 15 − 6?", ["8", "9", "11"], "9"),
        ("¿Qué número falta? 15 − ? = 9", ["5", "6", "7", "24"], "6"),
        ("¿Cuánto es 27 + 16?", ["33", "43", "42"], "43"),
        ("Tienes 20 pesos y gastas 12. ¿Cuántos pesos te quedan?", ["8", "10", "32"], "8"),
    ]),
    ("Multiplicaciones", "Practica las tablas de multiplicar.", [
        ("¿Cuánto es 7 × 8?", ["54", "56", "63", "48"], "56"),
        ("¿Cuánto es 6 × 4?", ["24", "20", "28"], "24"),
        ("¿Cuánto es 9 × 3?", ["21", "27", "36"], "27"),
        ("Hay 4 bolsas con 5 canicas cada una. ¿Cuántas canicas hay?", ["9", "20", "25"], "20"),
        ("¿Cuánto es 8 × 6?", ["42", "46", "48"], "48"),
    ]),
    ("Repartir y dividir", "Reparte en partes iguales.", [
        ("Ana reparte 12 dulces entre 3 amigos. ¿Cuántos recibe cada uno?",
         ["3", "4", "6"], "4"),
        ("¿Cuánto es 20 ÷ 5?", ["4", "5", "15"], "4"),
        ("¿Cuánto es 18 ÷ 2?", ["8", "9", "16"], "9"),
        ("Hay 24 lápices en cajas de 6. ¿Cuántas cajas se llenan?", ["3", "4", "5"], "4"),
        ("¿Qué número falta? ? ÷ 3 = 5", ["8", "12", "15"], "15"),
    ]),
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga la clase, los niños y las actividades solo si no hay ninguna clase."""
    if sesion.exec(select(Clase)).first():
        return
    clase = Clase(nombre="Clase de ejemplo", codigo="MAT123")
    sesion.add(clase)
    sesion.flush()
    for alias, avatar in NINOS:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))
    for orden, (titulo, descripcion, preguntas) in enumerate(ACTIVIDADES, start=1):
        actividad = Actividad(titulo=titulo, descripcion=descripcion, orden=orden)
        sesion.add(actividad)
        sesion.flush()
        for enunciado, opciones, correcta in preguntas:
            sesion.add(Pregunta(enunciado=enunciado, opciones=opciones,
                                respuesta_correcta=correcta, actividad_id=actividad.id))
    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el usuario docente con la contraseña de la variable de entorno, si no hay ninguno."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if contrasena and not sesion.exec(select(Docente)).first():
        crear_docente(sesion, "docente", contrasena)
