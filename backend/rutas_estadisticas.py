from flask import Blueprint
from flask import render_template
from flask import request
from flask import session

from administradores import consultar_ciclos
from estadisticas import obtener_estadisticas


def crear_rutas_estadisticas(requiere_rol):

    estadisticas = Blueprint(
        "estadisticas",
        __name__
    )


    # FUNCION COMPARTIDA

    def mostrar_panel(rol, identificador, plantilla):

        ciclos = consultar_ciclos()

        anio_predeterminado = (
            ciclos[0]["anio"] if ciclos else 2026
        )

        anio = request.args.get(
            "anio",
            anio_predeterminado,
            type=int
        )

        datos = obtener_estadisticas(
            rol,
            identificador,
            anio
        )

        return render_template(
            "estadisticas/panel.html",
            plantilla_base=plantilla,
            rol=rol,
            ciclos=ciclos,
            anio=anio,
            datos=datos,
            graficos=datos["graficos"]
        )


    # ESTUDIANTE

    @estadisticas.route("/estudiante/estadisticas")
    @requiere_rol("Estudiante")
    def estudiante():

        return mostrar_panel(
            "Estudiante",
            session["id_estudiante"],
            "base_estudiante.html"
        )


    # PROFESOR

    @estadisticas.route("/profesor/estadisticas")
    @requiere_rol("Profesor")
    def profesor():

        return mostrar_panel(
            "Profesor",
            session["id_profesor"],
            "base_profesor.html"
        )


    # ADMINISTRADOR

    @estadisticas.route("/administrador/estadisticas")
    @requiere_rol("Administrador")
    def administrador():

        return mostrar_panel(
            "Administrador",
            None,
            "base_administrador.html"
        )


    return estadisticas