from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import flash
from flask import abort

from autenticacion import crear_usuario

from administradores import consultar_usuarios
from administradores import cambiar_estado_usuario
from administradores import consultar_estudiantes
from administradores import consultar_profesores
from administradores import consultar_materias
from administradores import consultar_cursos
from administradores import consultar_inscripciones
from administradores import consultar_asignaciones_generales
from administradores import consultar_ciclos
from administradores import consultar_periodos_generales
from administradores import consultar_registros

from crud_administrador import obtener_modulo
from crud_administrador import obtener_campos
from crud_administrador import obtener_registro
from crud_administrador import crear_registro
from crud_administrador import editar_registro


def crear_rutas_administrador(requiere_rol):

    admin = Blueprint(
        "admin",
        __name__,
        url_prefix="/administrador"
    )


    # ==========================================
    # GESTION DE USUARIOS
    # ==========================================

    @admin.route("/usuarios", methods=["GET", "POST"])
    @requiere_rol("Administrador")
    def usuarios():

        estudiantes = consultar_estudiantes()
        profesores = consultar_profesores()

        if request.method == "POST":

            correo = request.form.get("correo", "").strip()
            contrasena = request.form.get("contrasena", "")
            rol = request.form.get("rol", "")

            id_estudiante = None
            id_profesor = None

            try:

                if rol == "Estudiante":

                    id_estudiante = int(
                        request.form.get("id_estudiante", "")
                    )

                    ids = {
                        e["id_estudiante"] for e in estudiantes
                    }

                    if id_estudiante not in ids:

                        raise ValueError

                elif rol == "Profesor":

                    id_profesor = int(
                        request.form.get("id_profesor", "")
                    )

                    ids = {
                        p["id_profesor"] for p in profesores
                    }

                    if id_profesor not in ids:

                        raise ValueError

                elif rol != "Administrador":

                    raise ValueError

                if not correo or "@" not in correo:

                    raise ValueError

                if len(contrasena) < 8:

                    raise ValueError

                mensaje = crear_usuario(
                    correo,
                    contrasena,
                    rol,
                    id_estudiante=id_estudiante,
                    id_profesor=id_profesor
                )

                if mensaje.startswith("Error:"):

                    mensaje = (
                        "No se pudo crear la cuenta. "
                        "Comproba que no exista previamente."
                    )

                flash(mensaje)

            except ValueError:

                flash("Los datos ingresados no son validos")

            return redirect(url_for("admin.usuarios"))

        return render_template(
            "administrador/usuarios.html",
            usuarios=consultar_usuarios(),
            estudiantes=estudiantes,
            profesores=profesores
        )


    # ==========================================
    # ACTIVAR Y DESACTIVAR USUARIOS
    # ==========================================

    @admin.route(
        "/usuarios/<int:id_usuario>/estado",
        methods=["POST"]
    )
    @requiere_rol("Administrador")
    def estado_usuario(id_usuario):

        mensaje = cambiar_estado_usuario(
            id_usuario,
            session["id_usuario"]
        )

        flash(mensaje)

        return redirect(url_for("admin.usuarios"))


    # ==========================================
    # CONSULTAR REGISTROS
    # ==========================================

    @admin.route("/registros/<seccion>")
    @requiere_rol("Administrador")
    def registros(seccion):

        secciones = {

            "estudiantes": consultar_estudiantes,

            "profesores": consultar_profesores,

            "materias": consultar_materias,

            "cursos": consultar_cursos,

            "inscripciones": consultar_inscripciones,

            "asignaciones": consultar_asignaciones_generales,

            "ciclos": consultar_ciclos,

            "periodos": consultar_periodos_generales,

            "especialidades": lambda: consultar_registros("""
                SELECT id_especialidad, nombre, descripcion
                FROM especialidades
                ORDER BY nombre
            """)
        }

        modulo = obtener_modulo(seccion)

        if seccion not in secciones or modulo is None:

            abort(404)

        datos = secciones[seccion]()

        columnas = []

        if datos:

            columnas = list(datos[0].keys())

        return render_template(
            "administrador/registros.html",
            titulo=modulo["titulo"],
            columnas=columnas,
            datos=datos,
            seccion=seccion,
            id_campo=modulo["id"],
            permite_editar=seccion not in [
                "cursos", "ciclos", "asignaciones"
            ]
        )


    # ==========================================
    # CREAR REGISTRO
    # ==========================================

    @admin.route(
        "/registros/<seccion>/nuevo",
        methods=["GET", "POST"]
    )
    @requiere_rol("Administrador")
    def nuevo_registro(seccion):

        modulo = obtener_modulo(seccion)

        if modulo is None:

            abort(404)

        datos = {}

        if request.method == "POST":

            datos = request.form.to_dict()

            try:

                mensaje = crear_registro(
                    seccion,
                    request.form
                )

                flash(mensaje)

                return redirect(url_for(
                    "admin.registros",
                    seccion=seccion
                ))

            except ValueError as error:

                flash(str(error))

        return render_template(
            "administrador/formulario.html",
            titulo=modulo["titulo"],
            campos=obtener_campos(seccion),
            datos=datos,
            seccion=seccion,
            modo="crear",
            campos_bloqueados=[]
        )


    # ==========================================
    # EDITAR REGISTRO
    # ==========================================

    @admin.route(
        "/registros/<seccion>/<int:id_registro>/editar",
        methods=["GET", "POST"]
    )
    @requiere_rol("Administrador")
    def modificar_registro(seccion, id_registro):

        modulo = obtener_modulo(seccion)

        if modulo is None:

            abort(404)

        if seccion in ["cursos", "ciclos", "asignaciones"]:

            abort(403)

        datos = obtener_registro(
            seccion,
            id_registro
        )

        if datos is None:

            abort(404)

        campos_bloqueados = {

            "inscripciones": [
                "id_estudiante",
                "id_curso",
                "id_ciclo"
            ],

            "periodos": [
                "id_ciclo",
                "fecha_inicio",
                "fecha_fin"
            ]

        }.get(seccion, [])

        if request.method == "POST":

            try:

                mensaje = editar_registro(
                    seccion,
                    id_registro,
                    request.form
                )

                flash(mensaje)

                return redirect(url_for(
                    "admin.registros",
                    seccion=seccion
                ))

            except ValueError as error:

                flash(str(error))

                for nombre, valor in request.form.items():

                    if nombre not in campos_bloqueados:

                        datos[nombre] = valor

        return render_template(
            "administrador/formulario.html",
            titulo=modulo["titulo"],
            campos=obtener_campos(seccion),
            datos=datos,
            seccion=seccion,
            modo="editar",
            campos_bloqueados=campos_bloqueados
        )


    return admin