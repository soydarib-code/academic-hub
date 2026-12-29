from conexion import conectar
from datetime import date
from mysql.connector import Error


# ==========================================
# ESTADOS DE ASISTENCIA
# ==========================================

ESTADOS = [
    "Presente",
    "Ausente",
    "Tarde",
    "Justificado"
]


# ==========================================
# VERIFICAR ASIGNACION DEL PROFESOR
# ==========================================

def verificar_asignacion(cursor, id_profesor, id_asignacion):

    cursor.execute("""
        SELECT
            asignaciones.id_curso,
            asignaciones.id_ciclo,
            ciclos_lectivos.fecha_inicio,
            ciclos_lectivos.fecha_fin
        FROM asignaciones
        INNER JOIN ciclos_lectivos
            ON asignaciones.id_ciclo =
               ciclos_lectivos.id_ciclo
        WHERE asignaciones.id_asignacion = %s
        AND asignaciones.id_profesor = %s
    """, (id_asignacion, id_profesor))

    return cursor.fetchone()


# ==========================================
# CONSULTAR ASISTENCIAS
# ==========================================

def consultar_asistencias_curso(
    id_profesor,
    id_asignacion,
    fecha
):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    try:

        asignacion = verificar_asignacion(
            cursor,
            id_profesor,
            id_asignacion
        )

        if asignacion is None:

            raise PermissionError("Acceso denegado")

        cursor.execute("""
            SELECT
                inscripciones.id_inscripcion,
                estudiantes.id_estudiante,
                estudiantes.nombre,
                estudiantes.apellido,
                asistencias.id_asistencia,
                asistencias.estado,
                asistencias.observaciones

            FROM inscripciones

            INNER JOIN estudiantes
                ON inscripciones.id_estudiante =
                   estudiantes.id_estudiante

            LEFT JOIN asistencias
                ON inscripciones.id_inscripcion =
                   asistencias.id_inscripcion
                AND asistencias.fecha = %s

            WHERE inscripciones.id_curso = %s
            AND inscripciones.id_ciclo = %s
            AND inscripciones.fecha_inscripcion <= %s

            ORDER BY estudiantes.apellido,
                     estudiantes.nombre
        """, (
            fecha,
            asignacion["id_curso"],
            asignacion["id_ciclo"],
            fecha
        ))

        return cursor.fetchall()

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# GUARDAR ASISTENCIAS
# ==========================================

def guardar_asistencias(
    id_profesor,
    id_asignacion,
    fecha,
    registros
):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    try:

        asignacion = verificar_asignacion(
            cursor,
            id_profesor,
            id_asignacion
        )

        if asignacion is None:

            raise PermissionError("Acceso denegado")


        # Validar fecha

        if fecha > date.today():

            raise ValueError(
                "No se pueden registrar asistencias futuras"
            )

        if (
            fecha < asignacion["fecha_inicio"]
            or fecha > asignacion["fecha_fin"]
        ):

            raise ValueError(
                "La fecha esta fuera del ciclo lectivo"
            )


        # Obtener las inscripciones permitidas

        cursor.execute("""
            SELECT id_inscripcion
            FROM inscripciones
            WHERE id_curso = %s
            AND id_ciclo = %s
            AND fecha_inscripcion <= %s
            FOR UPDATE
        """, (
            asignacion["id_curso"],
            asignacion["id_ciclo"],
            fecha
        ))

        alumnos_permitidos = {
            alumno["id_inscripcion"]
            for alumno in cursor.fetchall()
        }

        if not alumnos_permitidos:

            raise ValueError(
                "No hay estudiantes para registrar"
            )

        ids_recibidos = [
            registro["id_inscripcion"]
            for registro in registros
        ]

        if (
            len(ids_recibidos) != len(alumnos_permitidos)
            or set(ids_recibidos) != alumnos_permitidos
        ):

            raise PermissionError(
                "Los estudiantes enviados no corresponden al curso"
            )


        # Validar y guardar cada asistencia

        for registro in registros:

            id_inscripcion = registro["id_inscripcion"]

            estado = registro["estado"]

            observaciones = registro["observaciones"]

            if estado not in ESTADOS:

                raise ValueError(
                    "Estado de asistencia incorrecto"
                )

            if len(observaciones) > 255:

                raise ValueError(
                    "Las observaciones son demasiado largas"
                )

            cursor.execute("""
                INSERT INTO asistencias (
                    id_inscripcion,
                    fecha,
                    estado,
                    observaciones
                )
                VALUES (%s, %s, %s, %s)

                ON DUPLICATE KEY UPDATE
                    estado = %s,
                    observaciones = %s
            """, (
                id_inscripcion,
                fecha,
                estado,
                observaciones,
                estado,
                observaciones
            ))


        # Confirmar todos los cambios

        conexion.commit()

        return (
            f"Se guardaron correctamente "
            f"{len(registros)} asistencias"
        )

    except (PermissionError, ValueError):

        conexion.rollback()

        raise

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudieron guardar las asistencias"
        )

    finally:

        cursor.close()
        conexion.close()