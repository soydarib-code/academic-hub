from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import flash
from flask import abort

from datetime import date

from profesores import consultar_asignaciones
from administradores import consultar_ciclos

from asistencias import ESTADOS
from asistencias import consultar_asistencias_curso
from asistencias import guardar_asistencias


def crear_rutas_asistencias(requiere_rol):

    asistencia = Blueprint(
        "asistencia",
        __name__,
        url_prefix="/profesor"
    )


    # ==========================================
    # REGISTRO DE ASISTENCIAS
    # ==========================================

    @asistencia.route(
        "/asistencias",
        methods=["GET", "POST"]
    )
    @requiere_rol("Profesor")
    def registro():

        id_profesor = session["id_profesor"]

        anio = request.args.get(
            "anio", 2026, type=int
        )

        id_asignacion = request.args.get(
            "id_asignacion", type=int
        )

        fecha_texto = request.args.get(
            "fecha",
            date.today().isoformat()
        )

        try:

            fecha = date.fromisoformat(fecha_texto)

        except ValueError:

            abort(400)


        ciclos = consultar_ciclos()

        asignaciones = consultar_asignaciones(
            id_profesor,
            anio
        )

        alumnos = []

        ids_asignaciones = {
            asignacion["id_asignacion"]
            for asignacion in asignaciones
        }


        # Consultar estudiantes del curso seleccionado

        if id_asignacion is not None:

            if id_asignacion not in ids_asignaciones:

                abort(403)

            try:

                alumnos = consultar_asistencias_curso(
                    id_profesor,
                    id_asignacion,
                    fecha
                )

            except PermissionError:

                abort(403)


        # Procesar el formulario

        if request.method == "POST":

            if id_asignacion is None:

                abort(400)

            registros = []

            try:

                for alumno in alumnos:

                    id_inscripcion = alumno["id_inscripcion"]

                    estado = request.form.get(
                        f"estado_{id_inscripcion}", ""
                    )

                    observaciones = request.form.get(
                        f"observaciones_{id_inscripcion}", ""
                    ).strip()

                    registros.append({
                        "id_inscripcion": id_inscripcion,
                        "estado": estado,
                        "observaciones": observaciones
                    })

                mensaje = guardar_asistencias(
                    id_profesor,
                    id_asignacion,
                    fecha,
                    registros
                )

                flash(mensaje)

            except PermissionError:

                abort(403)

            except ValueError as error:

                flash(str(error))

            return redirect(url_for(
                "asistencia.registro",
                anio=anio,
                id_asignacion=id_asignacion,
                fecha=fecha.isoformat()
            ))


        # Calcular resumen de asistencias

        resumen = {
            estado: 0 for estado in ESTADOS
        }

        for alumno in alumnos:

            estado = alumno["estado"]

            if estado in resumen:

                resumen[estado] += 1


        return render_template(
            "profesor/asistencias.html",
            asignaciones=asignaciones,
            alumnos=alumnos,
            estados=ESTADOS,
            resumen=resumen,
            ciclos=ciclos,
            anio=anio,
            id_asignacion=id_asignacion,
            fecha=fecha.isoformat(),
            hoy=date.today().isoformat()
        )


    return asistencia