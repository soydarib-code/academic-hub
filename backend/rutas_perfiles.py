from flask import Blueprint
from flask import render_template
from flask import request
from flask import session
from flask import redirect
from flask import url_for
from flask import flash
from flask import abort

from perfiles import consultar_perfil
from perfiles import consultar_perfil_estudiante
from perfiles import consultar_perfil_profesor
from perfiles import cambiar_contrasena


def crear_rutas_perfiles(requiere_rol):

    perfiles = Blueprint(
        "perfiles",
        __name__
    )


    # ==========================================
    # MOSTRAR PERFIL
    # ==========================================

    def mostrar_perfil(rol, plantilla, endpoint):

        id_usuario = session["id_usuario"]

        perfil = consultar_perfil(id_usuario)

        if perfil is None:

            session.clear()

            return redirect(url_for("login"))

        if perfil["rol"] != rol:

            abort(403)


        # CAMBIAR CONTRASENA

        if request.method == "POST":

            actual = request.form.get(
                "contrasena_actual", ""
            )

            nueva = request.form.get(
                "contrasena_nueva", ""
            )

            confirmacion = request.form.get(
                "confirmar_contrasena", ""
            )

            try:

                mensaje = cambiar_contrasena(
                    id_usuario,
                    actual,
                    nueva,
                    confirmacion
                )

                session.clear()

                flash(
                    mensaje
                    + ". Volvé a iniciar sesión.",
                    "success"
                )

                return redirect(url_for("login"))

            except ValueError as error:

                flash(str(error), "error")

                return redirect(url_for(endpoint))


        # CONSULTAR INFORMACION ACADEMICA

        inscripciones = []

        asignaciones = []

        if rol == "Estudiante":

            inscripciones = consultar_perfil_estudiante(
                perfil["id_estudiante"]
            )

        elif rol == "Profesor":

            asignaciones = consultar_perfil_profesor(
                perfil["id_profesor"]
            )

        return render_template(
            "perfil/mi_perfil.html",
            plantilla_base=plantilla,
            perfil=perfil,
            inscripciones=inscripciones,
            asignaciones=asignaciones,
            rol=rol,
            endpoint=endpoint
        )


    # ==========================================
    # PERFIL DEL ESTUDIANTE
    # ==========================================

    @perfiles.route(
        "/estudiante/perfil",
        methods=["GET", "POST"]
    )
    @requiere_rol("Estudiante")
    def estudiante():

        return mostrar_perfil(
            "Estudiante",
            "base_estudiante.html",
            "perfiles.estudiante"
        )


    # ==========================================
    # PERFIL DEL PROFESOR
    # ==========================================

    @perfiles.route(
        "/profesor/perfil",
        methods=["GET", "POST"]
    )
    @requiere_rol("Profesor")
    def profesor():

        return mostrar_perfil(
            "Profesor",
            "base_profesor.html",
            "perfiles.profesor"
        )


    # ==========================================
    # PERFIL DEL ADMINISTRADOR
    # ==========================================

    @perfiles.route(
        "/administrador/perfil",
        methods=["GET", "POST"]
    )
    @requiere_rol("Administrador")
    def administrador():

        return mostrar_perfil(
            "Administrador",
            "base_administrador.html",
            "perfiles.administrador"
        )


    return perfiles