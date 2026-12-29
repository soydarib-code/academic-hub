// ==========================================
// REGISTRO DE ASISTENCIAS
// ==========================================

var formularioAsistencias = document.getElementById(
    "formularioAsistencias"
);

var marcarPresentes = document.getElementById(
    "marcarPresentes"
);

var selectoresAsistencia = document.querySelectorAll(
    ".selector-asistencia"
);


// ==========================================
// CAMBIAR COLOR SEGUN EL ESTADO
// ==========================================

function actualizarEstado(selector) {

    selector.classList.remove(
        "asistencia-presente",
        "asistencia-ausente",
        "asistencia-tarde",
        "asistencia-justificado"
    );

    if (selector.value === "Presente") {

        selector.classList.add("asistencia-presente");

    } else if (selector.value === "Ausente") {

        selector.classList.add("asistencia-ausente");

    } else if (selector.value === "Tarde") {

        selector.classList.add("asistencia-tarde");

    } else if (selector.value === "Justificado") {

        selector.classList.add("asistencia-justificado");

    }

}


// ==========================================
// ACTUALIZAR CONTADORES
// ==========================================

function actualizarResumen() {

    var contadores = {
        "Presente": 0,
        "Ausente": 0,
        "Tarde": 0,
        "Justificado": 0
    };

    for (var i = 0; i < selectoresAsistencia.length; i++) {

        var estado = selectoresAsistencia[i].value;

        if (estado in contadores) {

            contadores[estado]++;

        }

    }

    var tarjetas = document.querySelectorAll(
        ".asistencia-resumen"
    );

    for (var j = 0; j < tarjetas.length; j++) {

        var titulo = tarjetas[j].querySelector("h2");

        var numero = tarjetas[j].querySelector(
            ".numero-promedio"
        );

        if (titulo && numero) {

            numero.textContent = contadores[
                titulo.textContent.trim()
            ] || 0;

        }

    }

}


// ==========================================
// DETECTAR CAMBIOS
// ==========================================

for (var i = 0; i < selectoresAsistencia.length; i++) {

    actualizarEstado(selectoresAsistencia[i]);

    selectoresAsistencia[i].addEventListener(
        "change",
        function () {

            actualizarEstado(this);

            actualizarResumen();

        }
    );

}


// ==========================================
// MARCAR TODOS COMO PRESENTES
// ==========================================

if (marcarPresentes) {

    marcarPresentes.addEventListener("click", function () {

        for (var i = 0; i < selectoresAsistencia.length; i++) {

            selectoresAsistencia[i].value = "Presente";

            actualizarEstado(selectoresAsistencia[i]);

        }

        actualizarResumen();

    });

}


// ==========================================
// CONFIRMAR GUARDADO
// ==========================================

if (formularioAsistencias) {

    formularioAsistencias.addEventListener(
        "submit",
        function (evento) {

            var confirmar = window.confirm(
                "¿Deseas guardar las asistencias seleccionadas?"
            );

            if (!confirmar) {

                evento.preventDefault();

            }

        }
    );

}

actualizarResumen();