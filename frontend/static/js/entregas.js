// ==========================================
// FILTRAR ENTREGAS POR ESTADO
// ==========================================

var filtroEntregas = document.getElementById(
    "filtroEntregas"
);

var elementosEntregas = document.querySelectorAll(
    "[data-estado]"
);

var sinEntregas = document.getElementById(
    "sinEntregas"
);

if (filtroEntregas) {

    filtroEntregas.addEventListener("change", function () {

        var estadoSeleccionado = filtroEntregas.value;

        var cantidadVisible = 0;

        for (var i = 0; i < elementosEntregas.length; i++) {

            var estado = elementosEntregas[i].dataset.estado;

            var mostrar = (
                estadoSeleccionado === "todos" ||
                estado === estadoSeleccionado
            );

            elementosEntregas[i].hidden = !mostrar;

            if (mostrar) {

                cantidadVisible++;

            }

        }

        if (sinEntregas) {

            sinEntregas.hidden = (
                cantidadVisible !== 0 ||
                elementosEntregas.length === 0
            );

        }

    });

}


// ==========================================
// VALIDAR ENLACES
// ==========================================

function enlaceValido(enlace) {

    try {

        var url = new URL(enlace);

        return (
            url.protocol === "https:" &&
            url.hostname !== "" &&
            url.username === "" &&
            url.password === "" &&
            !/\s/.test(enlace)
        );

    } catch (error) {

        return false;

    }

}


// ==========================================
// CONFIRMAR ENTREGA
// ==========================================

var formulariosEntrega = document.querySelectorAll(
    ".formulario-entrega"
);

for (var i = 0; i < formulariosEntrega.length; i++) {

    var campoEnlace = formulariosEntrega[i].querySelector(
        'input[name="enlace"]'
    );

    if (campoEnlace) {

        campoEnlace.addEventListener("input", function () {

            this.setCustomValidity("");

        });

    }

    formulariosEntrega[i].addEventListener(
        "submit",
        function (evento) {

            var enlace = this.querySelector(
                'input[name="enlace"]'
            );

            if (!enlaceValido(enlace.value.trim())) {

                evento.preventDefault();

                enlace.setCustomValidity(
                    "Ingresa un enlace HTTPS valido"
                );

                enlace.reportValidity();

                return;

            }

            enlace.setCustomValidity("");

            var confirmar = window.confirm(
                "¿Confirmas la entrega de este trabajo?"
            );

            if (!confirmar) {

                evento.preventDefault();

            }

        }
    );

}


// ==========================================
// CONFIRMAR REVISION
// ==========================================

var formulariosRevision = document.querySelectorAll(
    ".formulario-revision"
);

for (var j = 0; j < formulariosRevision.length; j++) {

    formulariosRevision[j].addEventListener(
        "submit",
        function (evento) {

            var confirmar = window.confirm(
                "¿Confirmas que revisaste este trabajo? " +
                "El estudiante ya no podra modificar su entrega."
            );

            if (!confirmar) {

                evento.preventDefault();

            }

        }
    );

}