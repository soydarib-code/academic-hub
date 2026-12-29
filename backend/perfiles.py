from conexion import conectar
from administradores import consultar_registros

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from mysql.connector import Error


# ==========================================
# CONSULTAR PERFIL DEL USUARIO
# ==========================================

def consultar_perfil(id_usuario):

    registros = consultar_registros("""
        SELECT
            u.id_usuario,
            u.correo,
            u.activo,
            u.id_estudiante,
            u.id_profesor,
            r.nombre AS rol,

            COALESCE(
                e.nombre,
                p.nombre,
                'Administrador'
            ) AS nombre,

            COALESCE(
                e.apellido,
                p.apellido,
                ''
            ) AS apellido,

            e.fecha_nacimiento,

            COALESCE(
                e.correo,
                p.correo,
                u.correo
            ) AS correo_personal

        FROM usuarios u

        INNER JOIN roles r
            ON u.id_rol = r.id_rol

        LEFT JOIN estudiantes e
            ON u.id_estudiante = e.id_estudiante

        LEFT JOIN profesores p
            ON u.id_profesor = p.id_profesor

        WHERE u.id_usuario = %s

        AND u.activo = TRUE

    """, (id_usuario,))

    if not registros:

        return None

    perfil = registros[0]

    perfil["iniciales"] = (
        perfil["nombre"][:1]
        + perfil["apellido"][:1]
    ).upper()

    return perfil


# ==========================================
# INFORMACION ACADEMICA DEL ESTUDIANTE
# ==========================================

def consultar_perfil_estudiante(id_estudiante):

    return consultar_registros("""
        SELECT
            c.anio AS curso,
            c.division,

            COALESCE(
                esp.nombre,
                'Sin especialidad'
            ) AS especialidad,

            cl.anio AS ciclo,

            i.fecha_inscripcion,
            i.estado

        FROM inscripciones i

        INNER JOIN cursos c
            ON i.id_curso = c.id_curso

        LEFT JOIN especialidades esp
            ON c.id_especialidad = esp.id_especialidad

        INNER JOIN ciclos_lectivos cl
            ON i.id_ciclo = cl.id_ciclo

        WHERE i.id_estudiante = %s

        ORDER BY cl.anio DESC

    """, (id_estudiante,))


# ==========================================
# INFORMACION ACADEMICA DEL PROFESOR
# ==========================================

def consultar_perfil_profesor(id_profesor):

    return consultar_registros("""
        SELECT
            m.nombre AS materia,
            c.anio AS curso,
            c.division,

            COALESCE(
                esp.nombre,
                'Sin especialidad'
            ) AS especialidad,

            cl.anio AS ciclo

        FROM asignaciones a

        INNER JOIN materias m
            ON a.id_materia = m.id_materia

        INNER JOIN cursos c
            ON a.id_curso = c.id_curso

        LEFT JOIN especialidades esp
            ON c.id_especialidad = esp.id_especialidad

        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo

        WHERE a.id_profesor = %s

        ORDER BY
            cl.anio DESC,
            c.anio,
            c.division,
            m.nombre

    """, (id_profesor,))


# ==========================================
# VALIDAR NUEVA CONTRASENA
# ==========================================

def validar_contrasena(nueva, confirmacion):

    if nueva != confirmacion:

        raise ValueError(
            "Las contraseñas no coinciden"
        )

    if len(nueva) < 12:

        raise ValueError(
            "La contraseña debe tener al menos 12 caracteres"
        )

    if len(nueva) > 128:

        raise ValueError(
            "La contraseña no puede superar los 128 caracteres"
        )

    if not nueva.strip():

        raise ValueError(
            "La contraseña no puede estar vacía"
        )


# ==========================================
# CAMBIAR CONTRASENA
# ==========================================

def cambiar_contrasena(
    id_usuario,
    actual,
    nueva,
    confirmacion
):

    validar_contrasena(nueva, confirmacion)

    if not actual or len(actual) > 1024:

        raise ValueError(
            "Ingresa tu contraseña actual"
        )

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT
                id_usuario,
                contrasena_hash

            FROM usuarios

            WHERE id_usuario = %s

            AND activo = TRUE

            FOR UPDATE

        """, (id_usuario,))

        usuario = cursor.fetchone()

        if usuario is None:

            raise ValueError(
                "La cuenta no está disponible"
            )

        if not check_password_hash(
            usuario["contrasena_hash"],
            actual
        ):

            raise ValueError(
                "La contraseña actual es incorrecta"
            )

        if actual == nueva:

            raise ValueError(
                "La nueva contraseña debe ser diferente"
            )

        nuevo_hash = generate_password_hash(nueva)

        cursor.execute("""
            UPDATE usuarios

            SET contrasena_hash = %s

            WHERE id_usuario = %s

        """, (
            nuevo_hash,
            id_usuario
        ))

        conexion.commit()

        return "Contraseña actualizada correctamente"

    except ValueError:

        conexion.rollback()

        raise

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo actualizar la contraseña"
        )

    finally:

        cursor.close()

        conexion.close()