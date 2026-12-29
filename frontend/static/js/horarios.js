// ==========================================
// VALIDAR HORARIOS
// ==========================================

var formularioHorario = document.getElementById(
    "formularioHorario"
);

var horaInicio = document.getElementById("hora_inicio");
var horaFin = document.getElementById("hora_fin");

if (formularioHorario && horaInicio && horaFin) {

    function validarHoras() {

        if (
            horaInicio.value &&
            horaFin.value &&
            horaInicio.value >= horaFin.value
        ) {

            horaFin.setCustomValidity(
                "La hora de finalizacion debe ser posterior al inicio"
            );

        } else {

            horaFin.setCustomValidity("");

        }

    }

    horaInicio.addEventListener("change", validarHoras);

    horaFin.addEventListener("change", validarHoras);

    formularioHorario.addEventListener(
        "submit",
        function (evento) {

            validarHoras();

            if (!formularioHorario.checkValidity()) {

                evento.preventDefault();

                formularioHorario.reportValidity();

            }

        }
    );

    validarHoras();

}


// ==========================================
// CONFIRMAR ELIMINACION
// ==========================================

var formulariosEliminar = document.querySelectorAll(
    ".eliminar-horario"
);

for (var i = 0; i < formulariosEliminar.length; i++) {

    formulariosEliminar[i].addEventListener(
        "submit",
        function (evento) {

            var confirmar = window.confirm(
                "¿Seguro que queres eliminar este horario?"
            );

            if (!confirmar) {

                evento.preventDefault();

            }

        }
    );

}