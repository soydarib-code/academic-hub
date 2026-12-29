from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import flash
from flask import abort

from administradores import consultar_ciclos

from entregas import consultar_entregas_estudiante
from entregas import registrar_entrega
from entregas import consultar_tareas_profesor
from entregas import consultar_entregas_profesor
from entregas import revisar_entrega


def crear_rutas_entregas(requiere_rol):

    entregas = Blueprint("entregas", __name__)


    # ==========================================
    # ESTUDIANTE - CONSULTAR ENTREGAS
    # ==========================================

    @entregas.route(
        "/estudiante/entregas",
        methods=["GET"]
    )
    @requiere_rol("Estudiante")
    def estudiante():

        id_estudiante = session["id_estudiante"]

        anio = request.args.get(
            "anio", 2026, type=int
        )

        trabajos = consultar_entregas_estudiante(
            id_estudiante,
            anio
        )

        resumen = {

            "total": len(trabajos),

            "pendientes": sum(
                1 for trabajo in trabajos
                if trabajo["estado_visual"] == "Pendiente"
            ),

            "entregados": sum(
                1 for trabajo in trabajos
                if trabajo["estado_visual"] == "Entregado"
            ),

            "revisados": sum(
                1 for trabajo in trabajos
                if trabajo["estado_visual"] == "Revisado"
            )
        }

        return render_template(
            "estudiante/entregas.html",
            trabajos=trabajos,
            resumen=resumen,
            ciclos=consultar_ciclos(),
            anio=anio
        )


    # ==========================================
    # ESTUDIANTE - REALIZAR ENTREGA
    # ==========================================

    @entregas.route(
        "/estudiante/entregas/<int:id_tarea>/guardar",
        methods=["POST"]
    )
    @requiere_rol("Estudiante")
    def guardar(id_tarea):

        id_estudiante = session["id_estudiante"]

        anio = request.args.get(
            "anio", 2026, type=int
        )

        enlace = request.form.get("enlace", "")

        try:

            mensaje = registrar_entrega(
                id_estudiante,
                id_tarea,
                enlace
            )

            flash(mensaje, "success")

        except PermissionError:

            abort(403)

        except ValueError as error:

            flash(str(error), "error")

        return redirect(url_for(
            "entregas.estudiante",
            anio=anio
        ))


    # ==========================================
    # PROFESOR - CONSULTAR ENTREGAS
    # ==========================================

    @entregas.route(
        "/profesor/entregas",
        methods=["GET"]
    )
    @requiere_rol("Profesor")
    def profesor():

        id_profesor = session["id_profesor"]

        anio = request.args.get(
            "anio", 2026, type=int
        )

        id_tarea = request.args.get(
            "id_tarea", type=int
        )

        trabajos = consultar_tareas_profesor(
            id_profesor,
            anio
        )

        alumnos = []

        trabajo_seleccionado = None

        if id_tarea is not None:

            trabajo_seleccionado = next(
                (
                    trabajo for trabajo in trabajos
                    if trabajo["id_tarea"] == id_tarea
                ),
                None
            )

            if trabajo_seleccionado is None:

                abort(403)

            alumnos = consultar_entregas_profesor(
                id_profesor,
                id_tarea
            )

        resumen = {

            "total": len(alumnos),

            "pendientes": sum(
                1 for alumno in alumnos
                if alumno["estado_visual"] == "Pendiente"
            ),

            "entregados": sum(
                1 for alumno in alumnos
                if alumno["estado_visual"] == "Entregado"
            ),

            "revisados": sum(
                1 for alumno in alumnos
                if alumno["estado_visual"] == "Revisado"
            )
        }

        return render_template(
            "profesor/entregas.html",
            trabajos=trabajos,
            alumnos=alumnos,
            resumen=resumen,
            trabajo=trabajo_seleccionado,
            ciclos=consultar_ciclos(),
            anio=anio,
            id_tarea=id_tarea
        )


    # ==========================================
    # PROFESOR - MARCAR COMO REVISADO
    # ==========================================

    @entregas.route(
        "/profesor/entregas/<int:id_entrega>/revisar",
        methods=["POST"]
    )
    @requiere_rol("Profesor")
    def revisar(id_entrega):

        id_profesor = session["id_profesor"]

        anio = request.args.get(
            "anio", 2026, type=int
        )

        id_tarea = request.args.get(
            "id_tarea", type=int
        )

        try:

            mensaje = revisar_entrega(
                id_profesor,
                id_entrega
            )

            flash(mensaje, "success")

        except PermissionError:

            abort(403)

        except ValueError as error:

            flash(str(error), "error")

        return redirect(url_for(
            "entregas.profesor",
            anio=anio,
            id_tarea=id_tarea
        ))


    return entregas