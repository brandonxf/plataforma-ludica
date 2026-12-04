// Pantalla de juego: muestra preguntas y envía respuestas. El servidor decide si son correctas.

const partida = document.getElementById("partida");
const actividadId = Number(partida.dataset.actividad);
const $ = (id) => document.getElementById(id);

let preguntas = [];
let indice = 0;
let aciertos = 0;
const inicio = Date.now();

async function pedir(url, cuerpo) {
  const opciones = cuerpo
    ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(cuerpo) }
    : {};
  const respuesta = await fetch(url, opciones);
  if (!respuesta.ok) throw new Error(respuesta.status);
  return respuesta.json();
}

function fallo() {
  $("mensaje").textContent = "Algo salió mal. Vuelve a entrar e inténtalo de nuevo.";
}

function mostrar() {
  const pregunta = preguntas[indice];
  $("avance").textContent = `Pregunta ${indice + 1} de ${preguntas.length}`;
  $("enunciado").textContent = pregunta.enunciado;
  $("mensaje").textContent = "";
  $("siguiente").hidden = true;
  $("opciones").replaceChildren(
    ...pregunta.opciones.map((opcion) => {
      const boton = document.createElement("button");
      boton.className = "boton";
      boton.textContent = opcion;
      boton.addEventListener("click", () => responder(pregunta, opcion).catch(fallo));
      return boton;
    })
  );
}

async function responder(pregunta, opcion) {
  const botones = [...$("opciones").children];
  botones.forEach((boton) => (boton.disabled = true));
  const revision = await pedir(`/api/actividades/${actividadId}/respuestas`, {
    pregunta_id: pregunta.id,
    respuesta: opcion,
  });
  if (revision.correcta) aciertos += 1;
  $("mensaje").textContent = revision.correcta
    ? "Correcto. ¡Muy bien!"
    : `Incorrecto. La respuesta correcta es ${revision.respuesta_correcta}.`;
  $("siguiente").hidden = false;
}

async function terminar() {
  $("siguiente").hidden = true;
  $("opciones").replaceChildren();
  $("avance").textContent = "";
  const antes = (await pedir("/api/progreso")).niveles_abiertos.length;
  await pedir("/api/intentos", {
    actividad_id: actividadId,
    aciertos,
    total: preguntas.length,
    duracion_segundos: Math.round((Date.now() - inicio) / 1000),
  });
  $("enunciado").textContent = `Terminaste: ${aciertos} de ${preguntas.length} aciertos.`;
  const despues = (await pedir("/api/progreso")).niveles_abiertos.length;
  $("mensaje").textContent =
    despues > antes ? "¡Abriste el nivel siguiente!" : "No se abrió un nivel nuevo esta vez.";
}

$("siguiente").addEventListener("click", () => {
  indice += 1;
  if (indice < preguntas.length) mostrar();
  else terminar().catch(fallo);
});

pedir(`/api/actividades/${actividadId}/jugar`)
  .then((actividad) => {
    preguntas = actividad.preguntas;
    mostrar();
  })
  .catch(fallo);
