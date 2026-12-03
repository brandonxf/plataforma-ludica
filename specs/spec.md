# Especificación

## Contexto

Una editorial de textos de matemáticas para primaria quiere una plataforma web que acompañe sus libros. Los niños practican las cuatro operaciones y problemas cortos; el docente crea actividades y ve el avance de cada niño.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, cambiar y eliminar actividades, para controlar lo que practica mi grupo.

**Criterios de aceptación**

- Dado una actividad con título y 5 preguntas válidas, cuando el docente la crea, entonces la API responde 201 con el id de la actividad y de cada pregunta.
- Dado una actividad con 4 preguntas, cuando el docente intenta crearla, entonces la API responde 422.
- Dado una pregunta con 2 o 5 opciones, o cuya respuesta correcta no está en las opciones, cuando se envía, entonces la API responde 422.
- Dado una actividad existente, cuando el docente la elimina, entonces la API responde 204 y también se eliminan sus preguntas.

### H2. La plataforma inicia con contenido del curso

Como docente, quiero que la plataforma tenga contenido al iniciar, para usarla sin cargarlo a mano.

**Criterios de aceptación**

- Dado que la base de datos está vacía, cuando la aplicación inicia, entonces hay 1 clase, 3 niños ficticios y 3 actividades de 5 preguntas.
- Dado que la base de datos ya tiene una clase, cuando la aplicación inicia de nuevo, entonces siguen 1 clase, 3 niños y 3 actividades.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero entrar con el código de mi clase, mi alias y un avatar, para jugar sin correo.

**Criterios de aceptación**

- Dado un código de clase de 6 caracteres que existe, cuando el niño lo escribe, entonces ve la lista de alias de esa clase.
- Dado que el niño eligió su alias, cuando elige 1 de los 6 avatares (colibri, tortuga, delfin, jaguar, buho o rana), entonces entra a la plataforma.
- Dado un código que no existe, cuando el niño lo envía, entonces no entra y ve un mensaje de código no encontrado.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero saber enseguida si acerté, para aprender de cada respuesta.

**Criterios de aceptación**

- Dado una pregunta con 3 o 4 opciones, cuando el niño elige una, entonces ve «Correcto» o «Incorrecto» antes de la siguiente pregunta.
- Dado que el niño responde la última pregunta, cuando termina, entonces se guarda 1 intento con aciertos, total, duración en segundos y fecha.
- Dado que el niño abandona la actividad antes de la última pregunta, cuando sale, entonces no se guarda ningún intento.

### H5. La plataforma aplica la regla de la mecánica

Como niño, quiero desbloquear niveles según mis aciertos, para avanzar en el camino.

**Criterios de aceptación**

- Dado un niño nuevo, cuando ve el camino de niveles, entonces el nivel 1 está abierto y los demás cerrados.
- Dado un nivel de 5 preguntas, cuando el niño acierta 4 (80 %), entonces se abre el nivel siguiente.
- Dado un nivel de 5 preguntas, cuando el niño acierta 3 (60 %), entonces el nivel siguiente sigue cerrado.
- Dado un nivel ya abierto, cuando un intento posterior del nivel anterior obtiene menos de 80 %, entonces el nivel sigue abierto.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero ver el avance de cada niño, para saber a quién reforzar.

**Criterios de aceptación**

- Dado un niño con intentos de 60 % y 80 % en un nivel, cuando el docente consulta el progreso, entonces ve 80 % en ese nivel.
- Dado un niño con intentos de 40 y 50 segundos, cuando el docente consulta el progreso, entonces ve 90 segundos de juego.
- Dado un niño que completó 2 veces la misma actividad, cuando el docente consulta el progreso, entonces ve 1 actividad completada.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | Gestionar actividades con sus preguntas | H1 |
| RF2 | Cargar el contenido inicial una sola vez | H2 |
| RF3 | Permitir la entrada con código, alias y avatar | H3 |
| RF4 | Indicar el acierto y registrar el intento | H4 |
| RF5 | Abrir niveles con 80 % de aciertos | H5 |
| RF6 | Mostrar mejor porcentaje, tiempo y actividades completadas | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | No se pide correo al niño | El formulario de entrada no tiene campo de correo |
| RNF2 | Solo datos ficticios | Revisión de la carga inicial |
| RNF3 | Sin publicidad | Revisión de las plantillas |

## Casos límite

- Actividad inexistente: la API responde 404.
- Título vacío: la API responde 422.

## Fuera de alcance

- Completar el número que falta escribiéndolo; se plantea como pregunta con opciones.
- Ajuste automático de dificultad.
- Banco de preguntas de la editorial e informes para la editorial.
- Habilitar o deshabilitar niveles por grupo.
- Uso sin conexión.

## Criterios de terminado

Las pruebas de aceptación pasan, Ruff no reporta errores y el CI está en verde.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Quién ajusta la dificultad? | Cada nivel tiene una dificultad fija y creciente |
| ¿Cuántos niveles hay y cómo siguen los libros? | Se ordenan como los capítulos del libro |
| ¿Puede el docente habilitar un nivel? | No puede saltarse el 80 % |
| ¿El docente crea o elige de un banco? | Crea sus preguntas; no hay banco |
| ¿Debe funcionar sin conexión? | No; debe cargar con conexión lenta |
| ¿Qué pasa si el niño olvida su código o avatar? | El docente se lo recuerda |
| ¿Quién de la editorial ve las cifras? | Nadie en el MVP; solo el docente |
