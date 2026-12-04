# Plataforma lúdica de cursos para niños

## Descripción

Plataforma web para el curso de **Matemáticas** con la mecánica **Niveles**. Está dirigida a niños de primaria, que practican con preguntas, y a su docente, que gestiona las actividades y consulta el avance. Proyecto de Brandon Alexander Acevedo Pacheco.

## Funcionalidades

- H1. El docente crea, consulta, cambia y elimina actividades.
- H2. La plataforma inicia con una clase, tres niños ficticios y tres actividades.
- H3. El niño entra con el código de la clase, su alias y un avatar.
- H4. El niño resuelve una actividad y sabe de inmediato si acertó.
- H5. Cada actividad es un nivel; con 80 % de aciertos se abre el siguiente.
- H6. El docente consulta los intentos, las actividades completadas y el tiempo de juego de cada niño.

## Requisitos

- Python 3.11 o superior
- Git

## Ejecución local

En PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
$env:SECRET_KEY = "[clave larga y aleatoria]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
uvicorn app.main:app --reload
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
export SECRET_KEY="[clave larga y aleatoria]"
export DOCENTE_CONTRASENA="[contraseña del docente]"
uvicorn app.main:app --reload
```

La entrada del niño está en http://127.0.0.1:8000/entrar (código `MAT123`), la del docente en http://127.0.0.1:8000/docente/ingreso (usuario `docente`) y la documentación de la API en http://127.0.0.1:8000/docs.

## Pruebas

```bash
python -m pytest -v
ruff check .
```

## Despliegue

La aplicación se publica en Render con la configuración de `render.yaml`, que genera `SECRET_KEY`. La variable `DOCENTE_CONTRASENA` se agrega en la pestaña Environment del servicio. GitHub Actions ejecuta Ruff y las pruebas, y Render despliega `main` cuando el CI termina en verde.

## Dirección pública

https://plataforma-ludica-9f75.onrender.com

## Limitaciones conocidas

- En Render la base de datos es SQLite en un disco temporal. En el plan gratuito ese disco se borra con cada despliegue y al reactivar el servicio después de una suspensión por inactividad. Con él se pierden los intentos; el contenido inicial y el docente se crean de nuevo al iniciar.
- `GET /api/actividades` es público y muestra las respuestas correctas.
- El número de aciertos de cada intento lo envía el navegador; el servidor solo comprueba que sea posible.
- El bloqueo de niveles se aplica en las páginas, no en la API de juego.
