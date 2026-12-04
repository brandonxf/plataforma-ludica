"""Páginas HTML de la aplicación."""

import csv
import io
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import DocenteOpcional, NinoOpcional, SesionDep
from app.servicios import actividades, docentes, mecanica, ninos
from app.servicios.reporte import reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


def _formulario_codigo(request: Request, aviso: str | None = None):
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": aviso})


@router.get("/entrar", response_class=HTMLResponse)
def entrar(request: Request, codigo: str | None = None):
    if codigo:
        return RedirectResponse(f"/entrar/{codigo.strip().upper()}", status_code=303)
    return _formulario_codigo(request)


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir(codigo: str, request: Request, sesion: SesionDep):
    lista = ninos.ninos_de_la_clase(sesion, codigo)
    if lista is None:
        return _formulario_codigo(request, "Código de clase no encontrado.")
    contexto = {"codigo": codigo.upper(), "ninos": lista, "avatares": ninos.AVATARES}
    return plantillas.TemplateResponse(request, "elegir.html", contexto)


@router.post("/entrar/{codigo}")
def abrir_sesion(
    codigo: str,
    request: Request,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[ninos.Avatar, Form()],
):
    nino = ninos.ingresar(sesion, codigo, nino_id, avatar)
    if not nino:
        return _formulario_codigo(request, "No encontramos ese alias en la clase.")
    request.session["nino_id"] = nino.id
    return RedirectResponse("/juego", status_code=303)


def _a_entrar():
    return RedirectResponse("/entrar", status_code=303)


@router.get("/juego", response_class=HTMLResponse)
def juego(request: Request, sesion: SesionDep, nino: NinoOpcional):
    if not nino:
        return _a_entrar()
    contexto = {
        "nino": nino,
        "actividades": actividades.listar(sesion),
        "abiertos": mecanica.progreso(sesion, nino.id)["niveles_abiertos"],
    }
    return plantillas.TemplateResponse(request, "juego.html", contexto)


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def jugar(actividad_id: int, request: Request, sesion: SesionDep, nino: NinoOpcional):
    if not nino:
        return _a_entrar()
    actividad = actividades.consultar(sesion, actividad_id)
    if not actividad:
        raise HTTPException(404, "La actividad no existe")
    if actividad["orden"] not in mecanica.progreso(sesion, nino.id)["niveles_abiertos"]:
        return RedirectResponse("/juego", status_code=303)
    return plantillas.TemplateResponse(request, "jugar.html", {"actividad": actividad})


@router.post("/salir")
def salir(request: Request):
    request.session.pop("nino_id", None)
    return _a_entrar()


def _formulario_docente(request: Request, aviso: str | None = None):
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"aviso": aviso})


@router.get("/docente/ingreso", response_class=HTMLResponse)
def ingreso_docente(request: Request):
    return _formulario_docente(request)


@router.post("/docente/ingreso")
def abrir_sesion_docente(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
):
    docente = docentes.autenticar(sesion, usuario, contrasena)
    if not docente:
        return _formulario_docente(request, "Usuario o contraseña incorrectos.")
    request.session["docente_id"] = docente.id
    return RedirectResponse("/docente/reporte", status_code=303)


def _a_ingreso_docente():
    return RedirectResponse("/docente/ingreso", status_code=303)


@router.get("/docente/reporte", response_class=HTMLResponse)
def ver_reporte(
    request: Request, sesion: SesionDep, docente: DocenteOpcional, alias: str | None = None
):
    if not docente:
        return _a_ingreso_docente()
    filas = reporte(sesion, alias)
    for fila in filas:
        fila["niveles"] = mecanica.mejores_porcentajes(sesion, fila["nino_id"])
    contexto = {"filas": filas, "alias": alias or ""}
    return plantillas.TemplateResponse(request, "reporte.html", contexto)


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return _a_ingreso_docente()


@router.get("/docente/reporte.csv")
def descargar_reporte(sesion: SesionDep, docente: DocenteOpcional, alias: str | None = None):
    if not docente:
        return _a_ingreso_docente()
    salida = io.StringIO()
    escritor = csv.writer(salida)
    escritor.writerow(["alias", "intentos", "actividades_completadas", "minutos_de_juego"])
    for fila in reporte(sesion, alias):
        minutos = f"{fila['tiempo_juego_segundos'] / 60:.1f}"
        escritor.writerow(
            [fila["alias"], fila["intentos"], fila["actividades_completadas"], minutos]
        )
    cabeceras = {"Content-Disposition": 'attachment; filename="reporte.csv"'}
    return Response(salida.getvalue(), media_type="text/csv", headers=cabeceras)
