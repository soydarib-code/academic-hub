from conexion import conectar
from administradores import consultar_registros
from datetime import time
from mysql.connector import Error


# DIAS DE CURSADA

DIAS = [
    "Lunes",
    "Martes",
    "Miércoles",
    "Jueves",
    "Viernes"
]


# CONSULTAR ASIGNACIONES

def consultar_asignaciones_horarios(anio):

    return consultar_registros("""
        SELECT
            a.id_asignacion,
            m.nombre AS materia,
            c.anio AS curso,
            c.division,
            CONCAT(p.nombre, ' ', p.apellido) AS profesor
        FROM asignaciones a
        INNER JOIN materias m
            ON a.id_materia = m.id_materia
        INNER JOIN cursos c
            ON a.id_curso = c.id_curso
        INNER JOIN profesores p
            ON a.id_profesor = p.id_profesor
        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo
        WHERE cl.anio = %s
        ORDER BY c.anio, c.division, m.nombre
    """, (anio,))


# CONSULTAR HORARIOS

def consultar_horarios_generales(anio, id_profesor=None):

    consulta = """
        SELECT
            h.id_horario,
            h.id_asignacion,
            h.dia,
            TIME_FORMAT(h.hora_inicio, '%H:%i') AS hora_inicio,
            TIME_FORMAT(h.hora_fin, '%H:%i') AS hora_fin,
            h.aula,
            m.nombre AS materia,
            c.anio AS curso,
            c.division,
            CONCAT(p.nombre, ' ', p.apellido) AS profesor,
            cl.anio AS ciclo
        FROM horarios h
        INNER JOIN asignaciones a
            ON h.id_asignacion = a.id_asignacion
        INNER JOIN materias m
            ON a.id_materia = m.id_materia
        INNER JOIN cursos c
            ON a.id_curso = c.id_curso
        INNER JOIN profesores p
            ON a.id_profesor = p.id_profesor
        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo
        WHERE cl.anio = %s
    """

    parametros = [anio]

    if id_profesor is not None:

        consulta += " AND a.id_profesor = %s"

        parametros.append(id_profesor)

    consulta += """
        ORDER BY FIELD(
            h.dia,
            'Lunes',
            'Martes',
            'Miércoles',
            'Jueves',
            'Viernes'
        ), h.hora_inicio
    """

    return consultar_registros(
        consulta,
        tuple(parametros)
    )


# CONSULTAR UN HORARIO

def obtener_horario(id_horario):

    resultados = consultar_registros("""
        SELECT
            h.id_horario,
            h.id_asignacion,
            h.dia,
            TIME_FORMAT(h.hora_inicio, '%H:%i') AS hora_inicio,
            TIME_FORMAT(h.hora_fin, '%H:%i') AS hora_fin,
            h.aula,
            cl.anio AS ciclo
        FROM horarios h
        INNER JOIN asignaciones a
            ON h.id_asignacion = a.id_asignacion
        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo
        WHERE h.id_horario = %s
    """, (id_horario,))

    return resultados[0] if resultados else None


# CREAR Y MODIFICAR HORARIOS

def guardar_horario(
    id_asignacion,
    dia,
    hora_inicio,
    hora_fin,
    aula,
    anio,
    id_horario=None
):

    if dia not in DIAS:

        raise ValueError("El dia seleccionado no es valido")

    inicio = time.fromisoformat(hora_inicio)
    fin = time.fromisoformat(hora_fin)

    if inicio >= fin:

        raise ValueError(
            "La hora de finalizacion debe ser posterior al inicio"
        )

    if not aula.strip():

        raise ValueError("Debes ingresar un aula")

    aula = aula.strip()

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    bloqueo = False

    try:

        # Evitar guardados simultaneos que produzcan conflictos

        cursor.execute("""
            SELECT GET_LOCK(
                'academic_hub_horarios', 10
            ) AS adquirido
        """)

        bloqueo = cursor.fetchone()["adquirido"] == 1

        if not bloqueo:

            raise ValueError(
                "No se pudo reservar el horario. Intenta nuevamente"
            )

        # Obtener los datos de la asignacion

        cursor.execute("""
            SELECT
                a.id_profesor,
                a.id_curso,
                a.id_ciclo
            FROM asignaciones a
            INNER JOIN ciclos_lectivos cl
                ON a.id_ciclo = cl.id_ciclo
            WHERE a.id_asignacion = %s
            AND cl.anio = %s
        """, (id_asignacion, anio))

        asignacion = cursor.fetchone()

        if asignacion is None:

            raise ValueError("La asignacion no existe")

        if id_horario is not None:

            cursor.execute("""
                SELECT id_horario
                FROM horarios
                WHERE id_horario = %s
                FOR UPDATE
            """, (id_horario,))

            if cursor.fetchone() is None:

                raise ValueError("El horario no existe")

        # Detectar superposiciones

        consulta = """
            SELECT
                h.id_horario,
                h.aula,
                a.id_profesor,
                a.id_curso
            FROM horarios h
            INNER JOIN asignaciones a
                ON h.id_asignacion = a.id_asignacion
            WHERE h.dia = %s
            AND a.id_ciclo = %s
            AND h.hora_inicio < %s
            AND h.hora_fin > %s
            AND (
                a.id_profesor = %s
                OR a.id_curso = %s
                OR LOWER(TRIM(h.aula)) = LOWER(%s)
            )
        """

        parametros = [
            dia,
            asignacion["id_ciclo"],
            fin.isoformat(),
            inicio.isoformat(),
            asignacion["id_profesor"],
            asignacion["id_curso"],
            aula
        ]

        if id_horario is not None:

            consulta += " AND h.id_horario != %s"

            parametros.append(id_horario)

        cursor.execute(consulta, tuple(parametros))

        conflictos = cursor.fetchall()

        for conflicto in conflictos:

            if conflicto["id_profesor"] == asignacion["id_profesor"]:

                raise ValueError(
                    "El profesor ya tiene una clase en ese horario"
                )

            if conflicto["id_curso"] == asignacion["id_curso"]:

                raise ValueError(
                    "El curso ya tiene una clase en ese horario"
                )

            if conflicto["aula"].strip().lower() == aula.lower():

                raise ValueError(
                    "El aula ya esta ocupada en ese horario"
                )

            raise ValueError("Existe una superposicion de horarios")

        # Guardar en la base de datos

        valores = (
            id_asignacion,
            dia,
            inicio.isoformat(),
            fin.isoformat(),
            aula
        )

        if id_horario is None:

            cursor.execute("""
                INSERT INTO horarios (
                    id_asignacion,
                    dia,
                    hora_inicio,
                    hora_fin,
                    aula
                )
                VALUES (%s, %s, %s, %s, %s)
            """, valores)

            mensaje = "Horario creado correctamente"

        else:

            cursor.execute("""
                UPDATE horarios
                SET id_asignacion = %s,
                    dia = %s,
                    hora_inicio = %s,
                    hora_fin = %s,
                    aula = %s
                WHERE id_horario = %s
            """, valores + (id_horario,))

            mensaje = "Horario actualizado correctamente"

        conexion.commit()

        return mensaje

    except ValueError:

        conexion.rollback()
        raise

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo guardar el horario en MySQL"
        )

    finally:

        try:

            if bloqueo:

                cursor.execute("""
                    SELECT RELEASE_LOCK(
                        'academic_hub_horarios'
                    )
                """)

                cursor.fetchone()

        finally:

            cursor.close()
            conexion.close()


# ELIMINAR HORARIOS

def eliminar_horario(id_horario):

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute("""
            DELETE FROM horarios
            WHERE id_horario = %s
        """, (id_horario,))

        if cursor.rowcount == 0:

            return "El horario no existe"

        conexion.commit()

        return "Horario eliminado correctamente"

    except Error:

        conexion.rollback()

        return "No se pudo eliminar el horario"

    finally:

        cursor.close()
        conexion.close()