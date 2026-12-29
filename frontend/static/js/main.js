// ==========================================
// MENU HAMBURGUESA
// ==========================================

var menuToggle = document.getElementById("menuToggle");
var menuContenido = document.getElementById("menuContenido");

if (menuToggle && menuContenido) {

    function cerrarMenu() {

        menuContenido.classList.remove("activo");
        menuToggle.classList.remove("activo");

        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Abrir menú");

    }


    // Abrir y cerrar menu

    menuToggle.addEventListener("click", function () {

        var abierto = menuContenido.classList.toggle("activo");

        menuToggle.classList.toggle("activo", abierto);

        menuToggle.setAttribute("aria-expanded", abierto);

        if (abierto) {

            menuToggle.setAttribute("aria-label", "Cerrar menú");

        } else {

            menuToggle.setAttribute("aria-label", "Abrir menú");

        }

    });


    // Cerrar menu al seleccionar un enlace

    var enlaces = menuContenido.querySelectorAll("nav a");

    for (var i = 0; i < enlaces.length; i++) {

        enlaces[i].addEventListener("click", function () {

            cerrarMenu();

        });

    }


    // Cerrar menu con Escape

    document.addEventListener("keydown", function (evento) {

        if (evento.key === "Escape") {

            if (menuContenido.classList.contains("activo")) {

                cerrarMenu();

                menuToggle.focus();

            }

        }

    });


    // Restablecer menu en desktop

    window.addEventListener("resize", function () {

        if (window.innerWidth > 768) {

            cerrarMenu();

        }

    });

}


// ==========================================
// FORMULARIO DE CREACION DE USUARIOS
// ==========================================

var rolUsuario = document.getElementById("rolUsuario");
var campoEstudiante = document.getElementById("campoEstudiante");
var campoProfesor = document.getElementById("campoProfesor");

var selectorEstudiante = document.getElementById("id_estudiante");
var selectorProfesor = document.getElementById("id_profesor");

if (
    rolUsuario &&
    campoEstudiante &&
    campoProfesor &&
    selectorEstudiante &&
    selectorProfesor
) {

    function actualizarCamposUsuario() {

        var rol = rolUsuario.value;

        campoEstudiante.classList.add("campo-oculto");
        campoProfesor.classList.add("campo-oculto");

        selectorEstudiante.required = false;
        selectorProfesor.required = false;

        selectorEstudiante.disabled = true;
        selectorProfesor.disabled = true;

        if (rol === "Estudiante") {

            campoEstudiante.classList.remove("campo-oculto");

            selectorEstudiante.disabled = false;
            selectorEstudiante.required = true;

        } else if (rol === "Profesor") {

            campoProfesor.classList.remove("campo-oculto");

            selectorProfesor.disabled = false;
            selectorProfesor.required = true;

        }

    }

    rolUsuario.addEventListener(
        "change",
        actualizarCamposUsuario
    );

    actualizarCamposUsuario();

}


// ==========================================
// BUSCADOR DE REGISTROS
// ==========================================

var buscadorRegistros = document.getElementById("buscadorRegistros");
var tablaRegistros = document.getElementById("tablaRegistros");
var sinResultados = document.getElementById("sinResultados");

if (buscadorRegistros && tablaRegistros) {

    function normalizarTexto(texto) {

        return texto
            .toLowerCase()
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "");

    }

    buscadorRegistros.addEventListener("input", function () {

        var busqueda = normalizarTexto(
            buscadorRegistros.value.trim()
        );

        var filas = tablaRegistros.querySelectorAll("tbody tr");

        var cantidadVisible = 0;

        for (var i = 0; i < filas.length; i++) {

            var texto = normalizarTexto(
                filas[i].textContent
            );

            var coincide = texto.includes(busqueda);

            filas[i].hidden = !coincide;

            if (coincide) {

                cantidadVisible++;

            }

        }

        if (sinResultados) {

            sinResultados.hidden = cantidadVisible !== 0;

        }

    });

}


// ==========================================
// CONFIRMAR DESACTIVACION DE USUARIOS
// ==========================================

var botonesDesactivar = document.querySelectorAll(
    ".boton-desactivar"
);

for (var i = 0; i < botonesDesactivar.length; i++) {

    botonesDesactivar[i].addEventListener("click", function (evento) {

        var confirmar = window.confirm(
            "¿Seguro que queres desactivar esta cuenta?"
        );

        if (!confirmar) {

            evento.preventDefault();

        }

    });

}