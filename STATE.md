# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP completo, versión 1.0 (taller 9): entrada del niño, juego, mecánica Niveles, acceso del docente y reporte.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-16 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-16 | Trabajar cada tarea en una rama con pull request | Ningún cambio llega a main sin el CI en verde |
| 2026-11-16 | Escribir la prueba antes del código | Lo indica AGENTS.md y confirma que la prueba detecta el fallo |
| 2026-11-16 | La ruta /api/version lee proyecto.VERSION | La versión se cambia en un solo lugar |
| 2026-12-03 | La lógica de actividades vive en app/servicios | Las rutas quedan sin regla de negocio |
| 2026-12-03 | La carga inicial solo actúa si no hay clases | Reiniciar no duplica el contenido |
| 2026-12-03 | opciones se guarda en una columna JSON | Es una lista de textos |
| 2026-12-04 | El servidor revisa cada respuesta | El navegador no recibe la respuesta antes de que el niño responda |
| 2026-12-04 | La contraseña del docente se guarda como hash PBKDF2 | Nunca queda en texto plano |
| 2026-12-04 | Los niveles se calculan a partir de los intentos | No hace falta un modelo nuevo |

## Siguiente paso

Extras: mecánica en el reporte del docente y exportación a CSV.
