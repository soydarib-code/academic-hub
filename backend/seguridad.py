from flask import (
    request,
    session,
    redirect,
    url_for,
    abort,
    render_template
)

from datetime import datetime, timedelta, timezone

from werkzeug.security import check_password_hash

from conexion import conectar

import hashlib
import hmac
import os
import time


# ==========================================
# CONFIGURACION
# ==========================================

def configurar_seguridad(app):

    produccion = (
        os.getenv("APP_ENV", "development")
        == "production"
    )

    minutos_sesion = int(
        os.getenv("SESSION_MINUTES", "120")
    )

    app.config.update(

        SESSION_COOKIE_HTTPONLY=True,

        SESSION_COOKIE_SECURE=produccion,

        SESSION_COOKIE_SAMESITE="Lax",

        SESSION_REFRESH_EACH_REQUEST=False,

        PERMANENT_SESSION_LIFETIME=timedelta(
            minutes=minutos_sesion
        ),

        MAX_CONTENT_LENGTH=1024 * 1024,

        DEBUG=False

    )


# ==========================================
# GENERAR IDENTIFICADORES SEGUROS
# ==========================================

def generar_firma(clave_secreta, texto):

    if isinstance(clave_secreta, str):

        clave_secreta = clave_secreta.encode("utf-8")

    return hmac.new(

        clave_secreta,

        texto.encode("utf-8"),

        hashlib.sha256

    ).hexdigest()


# ==========================================
# CONSULTAR CREDENCIALES
# ==========================================

def consultar_credenciales(id_usuario):

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT contrasena_hash

            FROM usuarios

            WHERE id_usuario = %s

            AND activo = TRUE

        """, (id_usuario,))

        return cursor.fetchone()

    finally:

        cursor.close()

        conexion.close()


# ==========================================
# REGISTRAR SESION AUTENTICADA
# ==========================================

def registrar_sesion(app, id_usuario, contrasena):

    usuario = consultar_credenciales(id_usuario)

    if usuario is None:

        return False

    hash_actual = usuario["contrasena_hash"]

    if not check_password_hash(
        hash_actual,
        contrasena
    ):

        return False

    session["firma_sesion"] = generar_firma(

        app.secret_key,

        f"{id_usuario}:{hash_actual}"

    )

    session.permanent = True

    session["inicio_sesion"] = int(time.time())

    return True


# ==========================================
# VALIDAR SESIONES
# ==========================================

def validar_sesion(app):

    id_usuario = session.get("id_usuario")

    if id_usuario is None:

        return True

    firma_guardada = session.get("firma_sesion")

    inicio = session.get("inicio_sesion")

    if not firma_guardada or not inicio:

        return False

    duracion = int(
        os.getenv("SESSION_MINUTES", "120")
    ) * 60

    if time.time() - inicio >= duracion:

        return False

    usuario = consultar_credenciales(id_usuario)

    if usuario is None:

        return False

    firma_actual = generar_firma(

        app.secret_key,

        f"{id_usuario}:{usuario['contrasena_hash']}"

    )

    return hmac.compare_digest(
        firma_guardada,
        firma_actual
    )


# ==========================================
# LIMITAR INTENTOS DE LOGIN
# ==========================================

def comprobar_intentos(app, correo, direccion_ip):

    limite_cuenta = int(
        os.getenv("LOGIN_MAX_ATTEMPTS", "5")
    )

    limite_ip = int(
        os.getenv("LOGIN_IP_MAX_ATTEMPTS", "30")
    )

    ventana = int(
        os.getenv("LOGIN_WINDOW_MINUTES", "15")
    ) * 60

    ahora = int(time.time())

    bloque = ahora // ventana

    expiracion = datetime.fromtimestamp(

        (bloque + 1) * ventana,

        tz=timezone.utc

    ).replace(tzinfo=None)

    claves = [

        (
            generar_firma(
                app.secret_key,
                f"cuenta:{correo}:{bloque}"
            ),
            limite_cuenta
        ),

        (
            generar_firma(
                app.secret_key,
                f"ip:{direccion_ip}:{bloque}"
            ),
            limite_ip
        )

    ]

    claves.sort(key=lambda elemento: elemento[0])

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    permitido = True

    try:

        # Eliminar registros vencidos

        cursor.execute("""
            DELETE FROM intentos_login

            WHERE expira_en <= UTC_TIMESTAMP()
        """)

        # Registrar los intentos

        for clave, limite in claves:

            cursor.execute("""
                INSERT INTO intentos_login (
                    clave,
                    intentos,
                    expira_en
                )

                VALUES (%s, 1, %s)

                ON DUPLICATE KEY UPDATE

                    intentos = LEAST(
                        intentos + 1,
                        %s
                    )

            """, (
                clave,
                expiracion,
                limite + 1
            ))

            cursor.execute("""
                SELECT intentos

                FROM intentos_login

                WHERE clave = %s

                FOR UPDATE

            """, (clave,))

            registro = cursor.fetchone()

            if registro["intentos"] > limite:

                permitido = False

        conexion.commit()

        return permitido

    except Exception:

        conexion.rollback()

        raise

    finally:

        cursor.close()

        conexion.close()


# ==========================================
# INTEGRAR SEGURIDAD CON FLASK
# ==========================================

def registrar_seguridad(app):

    configurar_seguridad(app)


    # COMPROBAR LAS SOLICITUDES

    @app.before_request
    def proteger_solicitudes():

        if request.endpoint == "static":

            return None

        # Verificar sesion actual

        if session.get("id_usuario") is not None:

            if not validar_sesion(app):

                session.clear()

                return redirect(url_for("login"))

        # Limitar intentos de inicio de sesion

        if (
            request.endpoint == "login"
            and request.method == "POST"
        ):

            correo = request.form.get(
                "correo", ""
            ).strip().lower()

            direccion_ip = (
                request.remote_addr or "desconocida"
            )

            if not comprobar_intentos(
                app,
                correo,
                direccion_ip
            ):

                abort(429)

        return None


    # CABECERAS DE SEGURIDAD HTTP

    @app.after_request
    def agregar_cabeceras(respuesta):

        respuesta.headers["X-Content-Type-Options"] = (
            "nosniff"
        )

        respuesta.headers["X-Frame-Options"] = (
            "DENY"
        )

        respuesta.headers["Referrer-Policy"] = (
            "same-origin"
        )

        respuesta.headers["Permissions-Policy"] = (
            "camera=(), microphone=(), geolocation=()"
        )

        if request.endpoint != "static":

            respuesta.headers["Cache-Control"] = (
                "no-store, private"
            )

        if os.getenv("APP_ENV") == "production":

            respuesta.headers[
                "Strict-Transport-Security"
            ] = "max-age=31536000"

        return respuesta


    # PAGINAS PERSONALIZADAS DE ERROR

    errores = {

        400: (
            "Solicitud incorrecta",
            "No se pudo procesar la solicitud. "
            "Volvé a cargar la página e intentá nuevamente."
        ),

        403: (
            "Acceso denegado",
            "No tenés permisos para acceder "
            "a esta sección."
        ),

        404: (
            "Página no encontrada",
            "La página que estás buscando "
            "no existe o fue trasladada."
        ),

        413: (
            "Solicitud demasiado grande",
            "Los datos enviados superan "
            "el tamaño permitido."
        ),

        429: (
            "Demasiados intentos",
            "Superaste el límite de intentos de acceso. "
            "Volvé a intentarlo más tarde."
        ),

        500: (
            "Error del servidor",
            "Ocurrió un problema inesperado. "
            "Si persiste, comunicate con la administración."
        )

    }


    def mostrar_error(error):

        codigo = error.code

        titulo, mensaje = errores[codigo]

        destinos = {

            "Estudiante": "estudiante",

            "Profesor": "profesor",

            "Administrador": "administrador"

        }

        destino = destinos.get(
            session.get("rol"),
            "inicio"
        )

        return render_template(

            "errores/error.html",

            codigo=codigo,

            titulo_error=titulo,

            mensaje=mensaje,

            destino=destino

        ), codigo


    for codigo in errores:

        app.register_error_handler(
            codigo,
            mostrar_error
        )