from flask import Flask, render_template
from flask import request, redirect, url_for
from flask import session, abort, flash

from pathlib import Path
from dotenv import load_dotenv
from functools import wraps
from datetime import date
from decimal import Decimal, InvalidOperation

import os
import secrets


# ==========================================
# IMPORTACIONES DEL PROYECTO
# ==========================================

from conexion import conectar
from seguridad import registrar_seguridad, registrar_sesion

from autenticacion import iniciar_sesion

from estudiantes import consultar_estudiante
from estudiantes import consultar_notas
from estudiantes import consultar_promedios
from estudiantes import consultar_horarios
from estudiantes import consultar_asistencias
from estudiantes import resumen_asistencias
from estudiantes import consultar_trabajos
from estudiantes import consultar_evaluaciones

from profesores import consultar_profesor
from profesores import consultar_asignaciones
from profesores import consultar_alumnos
from profesores import evaluaciones_profesor
from profesores import calificaciones_profesor
from profesores import cargar_nota
from profesores import modificar_nota
from profesores import publicar_trabajo
from profesores import crear_evaluacion
from profesores import consultar_periodos
from profesores import consultar_tipos_evaluacion

from administradores import consultar_estadisticas

from rutas_administrador import crear_rutas_administrador
from rutas_asistencias import crear_rutas_asistencias
from rutas_horarios import crear_rutas_horarios
from rutas_entregas import crear_rutas_entregas
from rutas_estadisticas import crear_rutas_estadisticas
from rutas_perfiles import crear_rutas_perfiles


# ==========================================
# CONFIGURACION DE FLASK
# ==========================================

ruta = Path(__file__).resolve().parent.parent

load_dotenv(ruta / ".env")

app = Flask(
    __name__,
    template_folder=str(ruta / "frontend" / "templates"),
    static_folder=str(ruta / "frontend" / "static")
)

app.secret_key = os.environ["SECRET_KEY"]

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


# ==========================================
# PROTECCION CSRF
# ==========================================

def csrf_token():

    if "csrf_token" not in session:

        session["csrf_token"] = secrets.token_hex(32)

    return session["csrf_token"]


app.jinja_env.globals["csrf_token"] = csrf_token


@app.before_request
def verificar_formulario():

    if request.method == "POST":

        token = session.get("csrf_token", "")

        recibido = request.form.get("csrf_token", "")

        if not token or not secrets.compare_digest(
            token.encode("utf-8"),
            recibido.encode("utf-8")
        ):

            abort(400)


# ==========================================
# PROTECCION DE RUTAS Y ROLES
# ==========================================

def requiere_rol(rol):

    def decorador(funcion):

        @wraps(funcion)
        def verificar(*args, **kwargs):

            if "id_usuario" not in session:

                return redirect(url_for("login"))

            conexion = conectar()

            cursor = conexion.cursor(dictionary=True)

            try:

                cursor.execute("""
                    SELECT
                        usuarios.id_usuario,
                        usuarios.id_estudiante,
                        usuarios.id_profesor,
                        usuarios.correo,
                        roles.nombre AS rol

                    FROM usuarios

                    INNER JOIN roles
                        ON usuarios.id_rol = roles.id_rol

                    WHERE usuarios.id_usuario = %s

                    AND usuarios.activo = TRUE

                """, (session["id_usuario"],))

                usuario = cursor.fetchone()

            finally:

                cursor.close()
                conexion.close()

            if usuario is None:

                session.clear()

                return redirect(url_for("login"))

            if usuario["rol"] != rol:

                abort(403)

            session["rol"] = usuario["rol"]
            session["correo"] = usuario["correo"]
            session["id_estudiante"] = usuario["id_estudiante"]
            session["id_profesor"] = usuario["id_profesor"]

            return funcion(*args, **kwargs)

        return verificar

    return decorador


# ==========================================
# PAGINA PRINCIPAL
# ==========================================

@app.route("/")
def inicio():

    return render_template("index.html")


# ==========================================
# INICIO DE SESION
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        correo = request.form.get("correo", "").strip()

        contrasena = request.form.get("contrasena", "")

        usuario = iniciar_sesion(correo, contrasena)

        if usuario is None:

            error = "Correo o contraseña incorrectos"

        else:

            session.clear()

            if not registrar_sesion(app, usuario["id_usuario"], contrasena):
                session.clear()
                return redirect(url_for("login"))

            session["id_usuario"] = usuario["id_usuario"]
            session["correo"] = usuario["correo"]
            session["rol"] = usuario["rol"]
            session["id_estudiante"] = usuario["id_estudiante"]
            session["id_profesor"] = usuario["id_profesor"]

            if usuario["rol"] == "Estudiante":

                return redirect(url_for("estudiante"))

            elif usuario["rol"] == "Profesor":

                return redirect(url_for("profesor"))

            elif usuario["rol"] == "Administrador":

                return redirect(url_for("administrador"))

            else:

                session.clear()

                error = "Rol no reconocido"

    return render_template(
        "login.html",
        error=error
    )


# ==========================================
# PORTAL DEL ESTUDIANTE
# ==========================================

@app.route("/estudiante")
@requiere_rol("Estudiante")
def estudiante():

    datos = consultar_estudiante(
        session["id_estudiante"]
    )

    if datos is None:

        abort(404)

    return render_template(
        "estudiante.html",
        estudiante=datos
    )


# ESTUDIANTE - CALIFICACIONES

@app.route("/estudiante/notas")
@requiere_rol("Estudiante")
def estudiante_notas():

    notas = consultar_notas(
        session["id_estudiante"]
    )

    return render_template(
        "estudiante/notas.html",
        notas=notas
    )


# ESTUDIANTE - PROMEDIOS

@app.route("/estudiante/promedios")
@requiere_rol("Estudiante")
def estudiante_promedios():

    promedios = consultar_promedios(
        session["id_estudiante"]
    )

    return render_template(
        "estudiante/promedios.html",
        promedios=promedios
    )


# ESTUDIANTE - HORARIOS

@app.route("/estudiante/horarios")
@requiere_rol("Estudiante")
def estudiante_horarios():

    anio = request.args.get("anio", 2026, type=int)

    horarios = consultar_horarios(
        session["id_estudiante"],
        anio
    )

    return render_template(
        "estudiante/horarios.html",
        horarios=horarios,
        anio=anio
    )


# ESTUDIANTE - ASISTENCIAS

@app.route("/estudiante/asistencias")
@requiere_rol("Estudiante")
def estudiante_asistencias():

    anio = request.args.get("anio", 2026, type=int)

    asistencias = consultar_asistencias(
        session["id_estudiante"],
        anio
    )

    resumen = resumen_asistencias(
        session["id_estudiante"],
        anio
    )

    return render_template(
        "estudiante/asistencias.html",
        asistencias=asistencias,
        resumen=resumen,
        anio=anio
    )


# ESTUDIANTE - TRABAJOS PRACTICOS

@app.route("/estudiante/trabajos")
@requiere_rol("Estudiante")
def estudiante_trabajos():

    anio = request.args.get("anio", 2026, type=int)

    trabajos = consultar_trabajos(
        session["id_estudiante"],
        anio
    )

    return render_template(
        "estudiante/trabajos.html",
        trabajos=trabajos,
        anio=anio
    )


# ESTUDIANTE - EVALUACIONES

@app.route("/estudiante/evaluaciones")
@requiere_rol("Estudiante")
def estudiante_evaluaciones():

    anio = request.args.get("anio", 2026, type=int)

    evaluaciones = consultar_evaluaciones(
        session["id_estudiante"],
        anio
    )

    return render_template(
        "estudiante/evaluaciones.html",
        evaluaciones=evaluaciones,
        anio=anio
    )


# ==========================================
# PORTAL DEL PROFESOR
# ==========================================

@app.route("/profesor")
@requiere_rol("Profesor")
def profesor():

    datos = consultar_profesor(
        session["id_profesor"]
    )

    if datos is None:

        abort(404)

    return render_template(
        "profesor.html",
        profesor=datos
    )


# PROFESOR - CURSOS

@app.route("/profesor/cursos")
@requiere_rol("Profesor")
def profesor_cursos():

    anio = request.args.get("anio", 2026, type=int)

    asignaciones = consultar_asignaciones(
        session["id_profesor"],
        anio
    )

    return render_template(
        "profesor/cursos.html",
        asignaciones=asignaciones,
        anio=anio
    )


# PROFESOR - ALUMNOS

@app.route("/profesor/alumnos")
@requiere_rol("Profesor")
def profesor_alumnos():

    id_profesor = session["id_profesor"]

    anio = request.args.get("anio", 2026, type=int)

    id_asignacion = request.args.get(
        "id_asignacion", type=int
    )

    asignaciones = consultar_asignaciones(
        id_profesor,
        anio
    )

    alumnos = []

    if id_asignacion is not None:

        alumnos = consultar_alumnos(
            id_profesor,
            id_asignacion
        )

    return render_template(
        "profesor/alumnos.html",
        asignaciones=asignaciones,
        alumnos=alumnos,
        id_asignacion=id_asignacion,
        anio=anio
    )


# PROFESOR - CALIFICACIONES

@app.route("/profesor/calificaciones")
@requiere_rol("Profesor")
def profesor_calificaciones():

    id_profesor = session["id_profesor"]

    anio = request.args.get("anio", 2026, type=int)

    id_asignacion = request.args.get(
        "id_asignacion", type=int
    )

    asignaciones = consultar_asignaciones(
        id_profesor,
        anio
    )

    notas = []

    if id_asignacion is not None:

        notas = calificaciones_profesor(
            id_profesor,
            id_asignacion
        )

    return render_template(
        "profesor/calificaciones.html",
        asignaciones=asignaciones,
        notas=notas,
        anio=anio,
        id_asignacion=id_asignacion
    )


# PROFESOR - CARGAR NOTAS

@app.route(
    "/profesor/cargar_nota",
    methods=["GET", "POST"]
)
@requiere_rol("Profesor")
def profesor_cargar_nota():

    id_profesor = session["id_profesor"]

    anio = request.args.get("anio", 2026, type=int)

    id_asignacion = request.args.get(
        "id_asignacion", type=int
    )

    asignaciones = consultar_asignaciones(
        id_profesor,
        anio
    )

    alumnos = []
    evaluaciones = []

    if id_asignacion is not None:

        alumnos = consultar_alumnos(
            id_profesor,
            id_asignacion
        )

        evaluaciones = evaluaciones_profesor(
            id_profesor,
            id_asignacion
        )

    if request.method == "POST":

        try:

            id_inscripcion = int(
                request.form["id_inscripcion"]
            )

            id_evaluacion = int(
                request.form["id_evaluacion"]
            )

            nota = Decimal(
                request.form["nota"]
            )

            observaciones = request.form.get(
                "observaciones", ""
            )

            ids_alumnos = {
                a["id_inscripcion"] for a in alumnos
            }

            ids_evaluaciones = {
                e["id_evaluacion"] for e in evaluaciones
            }

            if (
                id_inscripcion not in ids_alumnos
                or id_evaluacion not in ids_evaluaciones
            ):

                abort(403)

            if not nota.is_finite() or not 1 <= nota <= 10:

                raise ValueError

            mensaje = cargar_nota(
                id_profesor,
                id_inscripcion,
                id_evaluacion,
                nota,
                observaciones
            )

            if mensaje.startswith("Error:"):

                mensaje = (
                    "No se pudo cargar la nota. "
                    "Comproba que no exista previamente."
                )

            flash(mensaje)

        except (ValueError, InvalidOperation, KeyError):

            flash("Los datos ingresados no son validos")

        return redirect(url_for(
            "profesor_cargar_nota",
            anio=anio,
            id_asignacion=id_asignacion
        ))

    return render_template(
        "profesor/cargar_nota.html",
        asignaciones=asignaciones,
        alumnos=alumnos,
        evaluaciones=evaluaciones,
        anio=anio,
        id_asignacion=id_asignacion
    )


# PROFESOR - MODIFICAR NOTAS

@app.route(
    "/profesor/modificar_nota/<int:id_calificacion>",
    methods=["GET", "POST"]
)
@requiere_rol("Profesor")
def profesor_modificar_nota(id_calificacion):

    id_profesor = session["id_profesor"]

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT
                calificaciones.id_calificacion,
                calificaciones.nota,
                estudiantes.nombre,
                estudiantes.apellido,
                evaluaciones.titulo AS evaluacion

            FROM calificaciones

            INNER JOIN inscripciones
                ON calificaciones.id_inscripcion =
                   inscripciones.id_inscripcion

            INNER JOIN estudiantes
                ON inscripciones.id_estudiante =
                   estudiantes.id_estudiante

            INNER JOIN evaluaciones
                ON calificaciones.id_evaluacion =
                   evaluaciones.id_evaluacion

            INNER JOIN asignaciones
                ON evaluaciones.id_asignacion =
                   asignaciones.id_asignacion

                AND inscripciones.id_curso =
                    asignaciones.id_curso

                AND inscripciones.id_ciclo =
                    asignaciones.id_ciclo

            WHERE calificaciones.id_calificacion = %s

            AND asignaciones.id_profesor = %s

        """, (
            id_calificacion,
            id_profesor
        ))

        calificacion = cursor.fetchone()

    finally:

        cursor.close()
        conexion.close()

    if calificacion is None:

        abort(404)

    if request.method == "POST":

        try:

            nueva_nota = Decimal(
                request.form["nota"]
            )

            if (
                not nueva_nota.is_finite()
                or not 1 <= nueva_nota <= 10
            ):

                raise ValueError

            mensaje = modificar_nota(
                id_profesor,
                id_calificacion,
                nueva_nota
            )

            if mensaje.startswith("Error:"):

                mensaje = "No se pudo modificar la nota"

            flash(mensaje)

        except (ValueError, InvalidOperation, KeyError):

            flash("La nota ingresada no es valida")

        return redirect(url_for(
            "profesor_modificar_nota",
            id_calificacion=id_calificacion
        ))

    return render_template(
        "profesor/modificar_nota.html",
        calificacion=calificacion
    )


# PROFESOR - TRABAJOS PRACTICOS

@app.route(
    "/profesor/trabajos",
    methods=["GET", "POST"]
)
@requiere_rol("Profesor")
def profesor_trabajos():

    id_profesor = session["id_profesor"]

    anio = request.args.get("anio", 2026, type=int)

    asignaciones = consultar_asignaciones(
        id_profesor,
        anio
    )

    if request.method == "POST":

        try:

            id_asignacion = int(
                request.form["id_asignacion"]
            )

            ids_asignaciones = {
                a["id_asignacion"] for a in asignaciones
            }

            if id_asignacion not in ids_asignaciones:

                abort(403)

            titulo = request.form["titulo"].strip()

            descripcion = request.form["descripcion"]

            fecha_entrega = date.fromisoformat(
                request.form["fecha_entrega"]
            )

            mensaje = publicar_trabajo(
                id_profesor,
                id_asignacion,
                titulo,
                descripcion,
                fecha_entrega
            )

            if mensaje.startswith("Error:"):

                mensaje = "No se pudo publicar el trabajo"

            flash(mensaje)

        except (ValueError, KeyError):

            flash("Los datos ingresados no son validos")

        return redirect(url_for(
            "profesor_trabajos",
            anio=anio
        ))

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT
                tareas.id_tarea,
                tareas.titulo,
                tareas.descripcion,
                tareas.fecha_publicacion,
                tareas.fecha_entrega,
                materias.nombre AS materia,
                cursos.anio AS curso,
                cursos.division

            FROM tareas

            INNER JOIN asignaciones
                ON tareas.id_asignacion =
                   asignaciones.id_asignacion

            INNER JOIN materias
                ON asignaciones.id_materia =
                   materias.id_materia

            INNER JOIN cursos
                ON asignaciones.id_curso =
                   cursos.id_curso

            INNER JOIN ciclos_lectivos
                ON asignaciones.id_ciclo =
                   ciclos_lectivos.id_ciclo

            WHERE asignaciones.id_profesor = %s

            AND ciclos_lectivos.anio = %s

            ORDER BY tareas.fecha_publicacion DESC

        """, (
            id_profesor,
            anio
        ))

        trabajos = cursor.fetchall()

    finally:

        cursor.close()
        conexion.close()

    return render_template(
        "profesor/trabajos.html",
        asignaciones=asignaciones,
        trabajos=trabajos,
        anio=anio
    )


# PROFESOR - EVALUACIONES

@app.route(
    "/profesor/evaluaciones",
    methods=["GET", "POST"]
)
@requiere_rol("Profesor")
def profesor_evaluaciones():

    id_profesor = session["id_profesor"]

    anio = request.args.get("anio", 2026, type=int)

    asignaciones = consultar_asignaciones(
        id_profesor,
        anio
    )

    periodos = consultar_periodos(anio)

    tipos = consultar_tipos_evaluacion()

    if request.method == "POST":

        try:

            id_asignacion = int(
                request.form["id_asignacion"]
            )

            ids_asignaciones = {
                a["id_asignacion"] for a in asignaciones
            }

            if id_asignacion not in ids_asignaciones:

                abort(403)

            id_periodo = int(
                request.form["id_periodo"]
            )

            id_tipo = int(
                request.form["id_tipo"]
            )

            titulo = request.form["titulo"].strip()

            descripcion = request.form["descripcion"]

            fecha = date.fromisoformat(
                request.form["fecha"]
            )

            if not titulo or len(titulo) > 100:

                raise ValueError

            mensaje = crear_evaluacion(
                id_profesor,
                id_asignacion,
                id_periodo,
                id_tipo,
                titulo,
                descripcion,
                fecha
            )

            if mensaje.startswith("Error:"):

                mensaje = "No se pudo crear la evaluacion"

            flash(mensaje)

        except (ValueError, KeyError):

            flash("Los datos ingresados no son validos")

        return redirect(url_for(
            "profesor_evaluaciones",
            anio=anio
        ))

    evaluaciones = []

    for asignacion in asignaciones:

        registros = evaluaciones_profesor(
            id_profesor,
            asignacion["id_asignacion"]
        )

        for registro in registros:

            registro["materia"] = asignacion["materia"]

            registro["curso"] = asignacion["curso"]

            registro["division"] = asignacion["division"]

            evaluaciones.append(registro)

    return render_template(
        "profesor/evaluaciones.html",
        asignaciones=asignaciones,
        periodos=periodos,
        tipos=tipos,
        evaluaciones=evaluaciones,
        anio=anio
    )


# ==========================================
# PORTAL DEL ADMINISTRADOR
# ==========================================

@app.route("/administrador")
@requiere_rol("Administrador")
def administrador():

    estadisticas = consultar_estadisticas()

    return render_template(
        "administrador.html",
        estadisticas=estadisticas
    )


# ==========================================
# CERRAR SESION
# ==========================================

@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==========================================
# REGISTRAR BLUEPRINTS
# ==========================================

app.register_blueprint(
    crear_rutas_administrador(requiere_rol)
)

app.register_blueprint(
    crear_rutas_asistencias(requiere_rol)
)

app.register_blueprint(
    crear_rutas_horarios(requiere_rol)
)

app.register_blueprint(
    crear_rutas_entregas(requiere_rol)
)


# ==========================================
# INICIAR SERVIDOR LOCAL
# ==========================================

app.register_blueprint(
    crear_rutas_estadisticas(requiere_rol)
)


app.register_blueprint(
    crear_rutas_perfiles(requiere_rol)
)


registrar_seguridad(app)


if __name__ == "__main__":

    app.run(debug=False)