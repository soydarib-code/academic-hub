from conexion import conectar
from administradores import consultar_registros

from datetime import date
from urllib.parse import urlsplit
from mysql.connector import Error

import re
import unicodedata


# ==========================================
# VALIDAR ENLACES
# ==========================================

def validar_enlace(enlace):

    enlace = enlace.strip()

    if not enlace or len(enlace) > 2048:

        raise ValueError("El enlace no es valido")

    if any(caracter.isspace() for caracter in enlace):

        raise ValueError("El enlace no debe contener espacios")

    partes = urlsplit(enlace)

    if (
        partes.scheme != "https"
        or not partes.hostname
        or partes.username is not None
        or partes.password is not None
    ):

        raise ValueError(
            "Debes ingresar un enlace HTTPS valido"
        )

    return enlace


# ==========================================
# NORMALIZAR TEXTOS
# ==========================================

def normalizar(texto):

    texto = unicodedata.normalize("NFD", texto)

    return "".join(
        letra for letra in texto
        if unicodedata.category(letra) != "Mn"
    ).lower().strip()


# ==========================================
# COMPROBAR ESTADOS DE MYSQL
# ==========================================

def obtener_estado_entregado(cursor):

    cursor.execute("""
        SHOW COLUMNS FROM entregas LIKE 'estado'
    """)

    columna = cursor.fetchone()

    if columna is None:

        raise ValueError(
            "No se encontro la columna estado"
        )

    tipo = columna["Type"]

    if tipo.lower().startswith("enum("):

        estados = re.findall(r"'([^']*)'", tipo)

        for estado in estados:

            if normalizar(estado) in [
                "entregado",
                "entregada",
                "enviado",
                "enviada",
                "presentado",
                "presentada"
            ]:

                return estado

        raise ValueError(
            "La tabla entregas no tiene un estado "
            "reconocido para registrar la entrega"
        )

    return "Entregado"


# ==========================================
# PREPARAR INFORMACION DE ENTREGA
# ==========================================

def preparar_entregas(registros):

    for registro in registros:

        enlace = registro.get("enlace")

        registro["enlace_seguro"] = None

        if enlace:

            try:

                registro["enlace_seguro"] = validar_enlace(
                    enlace
                )

            except ValueError:

                pass

        if registro.get("fecha_revision"):

            registro["estado_visual"] = "Revisado"

        elif registro.get("enlace_seguro"):

            registro["estado_visual"] = "Entregado"

        elif registro.get("id_entrega"):

            registro["estado_visual"] = (
                registro.get("estado") or "Pendiente"
            )

        else:

            registro["estado_visual"] = "Pendiente"

        fecha_real = registro.get("fecha_entregada")
        fecha_limite = registro.get("fecha_limite")

        if hasattr(fecha_real, "date"):

            fecha_real = fecha_real.date()

        if hasattr(fecha_limite, "date"):

            fecha_limite = fecha_limite.date()

        registro["fuera_de_termino"] = bool(
            fecha_real
            and fecha_limite
            and fecha_real > fecha_limite
        )

    return registros


# ==========================================
# ESTUDIANTE - CONSULTAR TRABAJOS
# ==========================================

def consultar_entregas_estudiante(id_estudiante, anio):

    registros = consultar_registros("""
        SELECT
            t.id_tarea,
            t.titulo,
            t.descripcion,
            t.fecha_publicacion,
            t.fecha_entrega AS fecha_limite,
            m.nombre AS materia,

            e.id_entrega,
            e.fecha_entrega AS fecha_entregada,
            e.estado,
            e.enlace,
            e.fecha_revision

        FROM tareas t

        INNER JOIN asignaciones a
            ON t.id_asignacion = a.id_asignacion

        INNER JOIN materias m
            ON a.id_materia = m.id_materia

        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo

        INNER JOIN inscripciones i
            ON i.id_curso = a.id_curso
            AND i.id_ciclo = a.id_ciclo

        LEFT JOIN entregas e
            ON e.id_tarea = t.id_tarea
            AND e.id_inscripcion = i.id_inscripcion

        WHERE i.id_estudiante = %s

        AND cl.anio = %s

        AND t.fecha_publicacion <= NOW()

        ORDER BY t.fecha_entrega DESC,
                 t.titulo

    """, (id_estudiante, anio))

    return preparar_entregas(registros)


# ==========================================
# ESTUDIANTE - REALIZAR ENTREGA
# ==========================================

def registrar_entrega(
    id_estudiante,
    id_tarea,
    enlace
):

    enlace = validar_enlace(enlace)

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        # Comprobar que el trabajo pertenece
        # al curso y ciclo del estudiante.

        cursor.execute("""
            SELECT
                i.id_inscripcion,
                t.fecha_entrega AS fecha_limite

            FROM tareas t

            INNER JOIN asignaciones a
                ON t.id_asignacion = a.id_asignacion

            INNER JOIN inscripciones i
                ON i.id_curso = a.id_curso
                AND i.id_ciclo = a.id_ciclo

            WHERE t.id_tarea = %s

            AND i.id_estudiante = %s

            AND t.fecha_publicacion <= NOW()

            FOR UPDATE

        """, (id_tarea, id_estudiante))

        inscripcion = cursor.fetchone()

        if inscripcion is None:

            raise PermissionError(
                "No podes entregar este trabajo"
            )

        id_inscripcion = inscripcion["id_inscripcion"]

        # Comprobar si existe una entrega anterior.

        cursor.execute("""
            SELECT
                id_entrega,
                fecha_revision

            FROM entregas

            WHERE id_tarea = %s

            AND id_inscripcion = %s

            FOR UPDATE

        """, (id_tarea, id_inscripcion))

        anteriores = cursor.fetchall()

        if len(anteriores) > 1:

            raise ValueError(
                "Existen entregas duplicadas. "
                "Contacta al administrador"
            )

        estado = obtener_estado_entregado(cursor)

        if anteriores:

            entrega = anteriores[0]

            if entrega["fecha_revision"] is not None:

                raise ValueError(
                    "No podes modificar un trabajo "
                    "que ya fue revisado"
                )

            cursor.execute("""
                UPDATE entregas

                SET enlace = %s,
                    fecha_entrega = NOW(),
                    estado = %s

                WHERE id_entrega = %s

            """, (
                enlace,
                estado,
                entrega["id_entrega"]
            ))

            mensaje = "Entrega actualizada correctamente"

        else:

            cursor.execute("""
                INSERT INTO entregas (
                    id_tarea,
                    id_inscripcion,
                    fecha_entrega,
                    estado,
                    enlace
                )

                VALUES (%s, %s, NOW(), %s, %s)

            """, (
                id_tarea,
                id_inscripcion,
                estado,
                enlace
            ))

            mensaje = "Trabajo entregado correctamente"

        conexion.commit()

        return mensaje

    except (ValueError, PermissionError):

        conexion.rollback()
        raise

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo guardar la entrega en MySQL"
        )

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# PROFESOR - CONSULTAR TRABAJOS PUBLICADOS
# ==========================================

def consultar_tareas_profesor(id_profesor, anio):

    return consultar_registros("""
        SELECT
            t.id_tarea,
            t.titulo,
            t.descripcion,
            t.fecha_publicacion,
            t.fecha_entrega AS fecha_limite,
            m.nombre AS materia,
            c.anio AS curso,
            c.division

        FROM tareas t

        INNER JOIN asignaciones a
            ON t.id_asignacion = a.id_asignacion

        INNER JOIN materias m
            ON a.id_materia = m.id_materia

        INNER JOIN cursos c
            ON a.id_curso = c.id_curso

        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo

        WHERE a.id_profesor = %s

        AND cl.anio = %s

        ORDER BY t.fecha_entrega DESC,
                 t.titulo

    """, (id_profesor, anio))


# ==========================================
# PROFESOR - CONSULTAR ENTREGAS
# ==========================================

def consultar_entregas_profesor(
    id_profesor,
    id_tarea
):

    registros = consultar_registros("""
        SELECT
            i.id_inscripcion,
            es.nombre,
            es.apellido,

            t.id_tarea,
            t.fecha_entrega AS fecha_limite,

            e.id_entrega,
            e.estado,
            e.enlace,
            e.fecha_entrega AS fecha_entregada,
            e.fecha_revision

        FROM tareas t

        INNER JOIN asignaciones a
            ON t.id_asignacion = a.id_asignacion

        INNER JOIN inscripciones i
            ON i.id_curso = a.id_curso
            AND i.id_ciclo = a.id_ciclo

        INNER JOIN estudiantes es
            ON i.id_estudiante = es.id_estudiante

        LEFT JOIN entregas e
            ON e.id_tarea = t.id_tarea
            AND e.id_inscripcion = i.id_inscripcion

        WHERE t.id_tarea = %s

        AND a.id_profesor = %s

        ORDER BY es.apellido,
                 es.nombre

    """, (id_tarea, id_profesor))

    return preparar_entregas(registros)


# ==========================================
# PROFESOR - REVISAR ENTREGA
# ==========================================

def revisar_entrega(id_profesor, id_entrega):

    conexion = conectar()

    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT
                e.id_entrega,
                e.enlace,
                e.fecha_revision

            FROM entregas e

            INNER JOIN tareas t
                ON e.id_tarea = t.id_tarea

            INNER JOIN asignaciones a
                ON t.id_asignacion = a.id_asignacion

            INNER JOIN inscripciones i
                ON e.id_inscripcion = i.id_inscripcion
                AND i.id_curso = a.id_curso
                AND i.id_ciclo = a.id_ciclo

            WHERE e.id_entrega = %s

            AND a.id_profesor = %s

            FOR UPDATE

        """, (id_entrega, id_profesor))

        entrega = cursor.fetchone()

        if entrega is None:

            raise PermissionError(
                "No tenes permiso para revisar esta entrega"
            )

        validar_enlace(entrega["enlace"] or "")

        if entrega["fecha_revision"] is not None:

            return "El trabajo ya fue revisado"

        cursor.execute("""
            UPDATE entregas

            SET fecha_revision = NOW()

            WHERE id_entrega = %s

        """, (id_entrega,))

        conexion.commit()

        return "Trabajo marcado como revisado"

    except (ValueError, PermissionError):

        conexion.rollback()
        raise

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo actualizar la entrega"
        )

    finally:

        cursor.close()
        conexion.close()