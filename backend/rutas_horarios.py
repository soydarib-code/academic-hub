from flask import Blueprint, render_template
from flask import request, redirect, url_for
from flask import session, flash, abort

from administradores import consultar_ciclos

from horarios import DIAS
from horarios import consultar_asignaciones_horarios
from horarios import consultar_horarios_generales
from horarios import obtener_horario
from horarios import guardar_horario
from horarios import eliminar_horario


def crear_rutas_horarios(requiere_rol):

    horarios = Blueprint("horarios", __name__)


    # ADMINISTRADOR - CONSULTAR HORARIOS

    @horarios.route("/administrador/horarios")
    @requiere_rol("Administrador")
    def administrador():

        anio = request.args.get("anio", 2026, type=int)

        registros = consultar_horarios_generales(anio)

        return render_template(
            "administrador/horarios.html",
            horarios=registros,
            ciclos=consultar_ciclos(),
            dias=DIAS,
            anio=anio
        )


    # ADMINISTRADOR - CREAR HORARIO

    @horarios.route(
        "/administrador/horarios/nuevo",
        methods=["GET", "POST"]
    )
    @requiere_rol("Administrador")
    def nuevo():

        anio = request.args.get("anio", 2026, type=int)

        datos = {}

        if request.method == "POST":

            datos = request.form.to_dict()

            try:

                mensaje = guardar_horario(
                    int(datos["id_asignacion"]),
                    datos["dia"],
                    datos["hora_inicio"],
                    datos["hora_fin"],
                    datos["aula"],
                    anio
                )

                flash(mensaje)

                return redirect(url_for(
                    "horarios.administrador",
                    anio=anio
                ))

            except (ValueError, KeyError) as error:

                flash(str(error))

        return render_template(
            "administrador/formulario_horario.html",
            datos=datos,
            asignaciones=consultar_asignaciones_horarios(anio),
            dias=DIAS,
            anio=anio,
            modo="crear"
        )


    # ADMINISTRADOR - EDITAR HORARIO

    @horarios.route(
        "/administrador/horarios/<int:id_horario>/editar",
        methods=["GET", "POST"]
    )
    @requiere_rol("Administrador")
    def editar(id_horario):

        datos = obtener_horario(id_horario)

        if datos is None:

            abort(404)

        anio = datos["ciclo"]

        if request.method == "POST":

            datos.update(request.form.to_dict())

            try:

                mensaje = guardar_horario(
                    int(datos["id_asignacion"]),
                    datos["dia"],
                    datos["hora_inicio"],
                    datos["hora_fin"],
                    datos["aula"],
                    anio,
                    id_horario
                )

                flash(mensaje)

                return redirect(url_for(
                    "horarios.administrador",
                    anio=anio
                ))

            except (ValueError, KeyError) as error:

                flash(str(error))

        return render_template(
            "administrador/formulario_horario.html",
            datos=datos,
            asignaciones=consultar_asignaciones_horarios(anio),
            dias=DIAS,
            anio=anio,
            modo="editar"
        )


    # ADMINISTRADOR - ELIMINAR HORARIO

    @horarios.route(
        "/administrador/horarios/<int:id_horario>/eliminar",
        methods=["POST"]
    )
    @requiere_rol("Administrador")
    def eliminar(id_horario):

        datos = obtener_horario(id_horario)

        if datos is None:

            abort(404)

        anio = datos["ciclo"]

        flash(eliminar_horario(id_horario))

        return redirect(url_for(
            "horarios.administrador",
            anio=anio
        ))


    # PROFESOR - CONSULTAR HORARIOS PROPIOS

    @horarios.route("/profesor/horarios")
    @requiere_rol("Profesor")
    def profesor():

        anio = request.args.get("anio", 2026, type=int)

        registros = consultar_horarios_generales(
            anio,
            session["id_profesor"]
        )

        return render_template(
            "profesor/horarios.html",
            horarios=registros,
            ciclos=consultar_ciclos(),
            dias=DIAS,
            anio=anio
        )


    return horarios