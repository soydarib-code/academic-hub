document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // MOSTRAR Y OCULTAR CONTRASENAS
    // ==========================================

    var botones = document.querySelectorAll(
        ".mostrar-contrasena"
    );

    for (var i = 0; i < botones.length; i++) {

        botones[i].addEventListener(
            "click",
            function () {

                var campo = document.getElementById(
                    this.dataset.campo
                );

                if (!campo) {

                    return;

                }

                var mostrar = campo.type === "password";

                campo.type = mostrar
                    ? "text"
                    : "password";

                this.textContent = mostrar
                    ? "Ocultar"
                    : "Mostrar";

                this.setAttribute(
                    "aria-pressed",
                    mostrar ? "true" : "false"
                );

            }
        );

    }


    // ==========================================
    // ELEMENTOS DEL FORMULARIO
    // ==========================================

    var formulario = document.getElementById(
        "formularioContrasena"
    );

    var actual = document.getElementById(
        "contrasena_actual"
    );

    var nueva = document.getElementById(
        "contrasena_nueva"
    );

    var confirmar = document.getElementById(
        "confirmar_contrasena"
    );

    var barra = document.getElementById(
        "barraContrasena"
    );

    var texto = document.getElementById(
        "textoContrasena"
    );

    var coincidencia = document.getElementById(
        "coincidenciaContrasena"
    );

    if (
        !formulario ||
        !actual ||
        !nueva ||
        !confirmar ||
        !barra ||
        !texto ||
        !coincidencia
    ) {

        return;

    }


    // ==========================================
    // INDICADOR DE LONGITUD
    // ==========================================

    function actualizarIndicador() {

        var longitud = Array.from(
            nueva.value
        ).length;

        var porcentaje = Math.min(
            longitud / 12 * 100,
            100
        );

        barra.style.width = porcentaje + "%";

        if (longitud === 0) {

            barra.style.backgroundColor = "#E5C9CE";

            texto.textContent =
                "Utilizá al menos 12 caracteres.";

        } else if (longitud < 12) {

            barra.style.backgroundColor = "#c76363";

            texto.textContent =
                "Faltan " +
                (12 - longitud) +
                " caracteres.";

        } else {

            barra.style.backgroundColor = "#459c72";

            texto.textContent =
                "Longitud mínima cumplida.";

        }

    }


    // ==========================================
    // COMPROBAR COINCIDENCIA
    // ==========================================

    function validarCoincidencia() {

        if (confirmar.value === "") {

            coincidencia.textContent = "";

            confirmar.setCustomValidity("");

            return;

        }

        if (nueva.value !== confirmar.value) {

            coincidencia.textContent =
                "Las contraseñas no coinciden.";

            coincidencia.style.color = "#ac3434";

            confirmar.setCustomValidity(
                "Las contraseñas no coinciden"
            );

        } else {

            coincidencia.textContent =
                "Las contraseñas coinciden.";

            coincidencia.style.color = "#267342";

            confirmar.setCustomValidity("");

        }

    }


    // ==========================================
    // VALIDAR MIENTRAS SE ESCRIBE
    // ==========================================

    nueva.addEventListener("input", function () {

        actualizarIndicador();

        validarCoincidencia();

        nueva.setCustomValidity("");

    });

    confirmar.addEventListener(
        "input",
        validarCoincidencia
    );

    actual.addEventListener("input", function () {

        nueva.setCustomValidity("");

    });


    // ==========================================
    // VALIDAR Y CONFIRMAR CAMBIO
    // ==========================================

    formulario.addEventListener(
        "submit",
        function (evento) {

            validarCoincidencia();

            nueva.setCustomValidity("");

            if (Array.from(nueva.value).length < 12) {

                nueva.setCustomValidity(
                    "La contraseña debe tener al menos 12 caracteres"
                );

            } else if (nueva.value.trim() === "") {

                nueva.setCustomValidity(
                    "La contraseña no puede estar vacía"
                );

            } else if (actual.value === nueva.value) {

                nueva.setCustomValidity(
                    "La nueva contraseña debe ser diferente"
                );

            }

            if (!formulario.checkValidity()) {

                evento.preventDefault();

                formulario.reportValidity();

                return;

            }

            var continuar = window.confirm(
                "¿Confirmás el cambio de contraseña? " +
                "Deberás volver a iniciar sesión."
            );

            if (!continuar) {

                evento.preventDefault();

            }

        }
    );

    actualizarIndicador();

});