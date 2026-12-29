from conexion import conectar
from datetime import date
from decimal import Decimal

def consultar_profesor(id_profesor):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT *
        FROM profesores
        WHERE id_profesor = %s;
    """

    cursor.execute(consulta, (id_profesor,))

    resultado = cursor.fetchone()

    cursor.close()
    conexion.close()

    return resultado

def consultar_asignaciones(id_profesor, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            asignaciones.id_asignacion,
            materias.nombre AS materia,
            cursos.anio AS curso,
            cursos.division,
            especialidades.nombre AS especialidad
        FROM asignaciones
        INNER JOIN materias
            ON asignaciones.id_materia = materias.id_materia
        INNER JOIN cursos
            ON asignaciones.id_curso = cursos.id_curso
        LEFT JOIN especialidades
            ON cursos.id_especialidad =
               especialidades.id_especialidad
        INNER JOIN ciclos_lectivos
            ON asignaciones.id_ciclo = ciclos_lectivos.id_ciclo
        WHERE asignaciones.id_profesor = %s
        AND ciclos_lectivos.anio = %s;
    """

    cursor.execute(consulta, (id_profesor, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

def consultar_alumnos(id_profesor, id_asignacion):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            inscripciones.id_inscripcion,
            estudiantes.id_estudiante,
            estudiantes.nombre,
            estudiantes.apellido
        FROM asignaciones
        INNER JOIN inscripciones
            ON asignaciones.id_curso = inscripciones.id_curso
            AND asignaciones.id_ciclo = inscripciones.id_ciclo
        INNER JOIN estudiantes
            ON inscripciones.id_estudiante =
               estudiantes.id_estudiante
        WHERE asignaciones.id_asignacion = %s
        AND asignaciones.id_profesor = %s
        ORDER BY estudiantes.apellido;
    """

    cursor.execute(
        consulta,
        (id_asignacion, id_profesor)
    )

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

def evaluaciones_profesor(id_profesor, id_asignacion):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            evaluaciones.id_evaluacion,
            evaluaciones.titulo,
            evaluaciones.fecha,
            tipos_evaluacion.nombre AS tipo
        FROM evaluaciones
        INNER JOIN asignaciones
            ON evaluaciones.id_asignacion =
               asignaciones.id_asignacion
        INNER JOIN tipos_evaluacion
            ON evaluaciones.id_tipo =
               tipos_evaluacion.id_tipo
        WHERE asignaciones.id_profesor = %s
        AND asignaciones.id_asignacion = %s
        ORDER BY evaluaciones.fecha;
    """

    cursor.execute(
        consulta,
        (id_profesor, id_asignacion)
    )

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados


def cargar_nota(id_profesor, id_inscripcion,
                id_evaluacion, nota, observaciones):

    if not Decimal("1") <= nota <= Decimal("10"):
        return "La nota debe estar entre 1 y 10"

    conexion = conectar()
    cursor = conexion.cursor()

    consulta = """
        INSERT INTO calificaciones
        (id_inscripcion, id_evaluacion, nota, observaciones)

        SELECT
            inscripciones.id_inscripcion,
            evaluaciones.id_evaluacion,
            %s,
            %s
        FROM evaluaciones
        INNER JOIN asignaciones
            ON evaluaciones.id_asignacion =
               asignaciones.id_asignacion
        INNER JOIN inscripciones
            ON asignaciones.id_curso = inscripciones.id_curso
            AND asignaciones.id_ciclo = inscripciones.id_ciclo
        WHERE asignaciones.id_profesor = %s
        AND inscripciones.id_inscripcion = %s
        AND evaluaciones.id_evaluacion = %s;
    """

    try:

        cursor.execute(
            consulta,
            (nota, observaciones, id_profesor,
             id_inscripcion, id_evaluacion)
        )

        cantidad = cursor.rowcount

        conexion.commit()

        if cantidad == 1:
            return "Calificacion cargada correctamente"

        return "El profesor no tiene permiso o los datos no coinciden"

    except Exception as error:

        conexion.rollback()

        return f"Error: {error}"

    finally:

        cursor.close()
        conexion.close()

def modificar_nota(id_profesor, id_calificacion, nueva_nota):

    if not Decimal("1") <= nueva_nota <= Decimal("10"):
        return "La nota debe estar entre 1 y 10"

    conexion = conectar()
    cursor = conexion.cursor()

    consulta = """
        UPDATE calificaciones
        INNER JOIN evaluaciones
            ON calificaciones.id_evaluacion =
               evaluaciones.id_evaluacion
        INNER JOIN asignaciones
            ON evaluaciones.id_asignacion =
               asignaciones.id_asignacion
        INNER JOIN inscripciones
            ON calificaciones.id_inscripcion =
               inscripciones.id_inscripcion
            AND inscripciones.id_curso = asignaciones.id_curso
            AND inscripciones.id_ciclo = asignaciones.id_ciclo

        SET calificaciones.nota = %s

        WHERE calificaciones.id_calificacion = %s
        AND asignaciones.id_profesor = %s;
    """

    try:

        cursor.execute(
            consulta,
            (nueva_nota, id_calificacion, id_profesor)
        )

        cantidad = cursor.rowcount

        conexion.commit()

        if cantidad > 0:
            return "Calificacion modificada correctamente"

        return "No se modificaron registros"

    except Exception as error:

        conexion.rollback()

        return f"Error: {error}"

    finally:

        cursor.close()
        conexion.close()

def calificaciones_profesor(id_profesor, id_asignacion):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            calificaciones.id_calificacion,
            estudiantes.nombre,
            estudiantes.apellido,
            evaluaciones.titulo AS evaluacion,
            calificaciones.nota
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
            AND inscripciones.id_curso = asignaciones.id_curso
            AND inscripciones.id_ciclo = asignaciones.id_ciclo
        WHERE asignaciones.id_profesor = %s
        AND asignaciones.id_asignacion = %s
        ORDER BY estudiantes.apellido;
    """

    cursor.execute(
        consulta,
        (id_profesor, id_asignacion)
    )

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

def publicar_trabajo(id_profesor, id_asignacion,
                     titulo, descripcion, fecha_entrega):

    fecha_publicacion = date.today()

    if fecha_entrega < fecha_publicacion:
        return "La fecha de entrega no es valida"

    if not titulo.strip() or len(titulo) > 100:
        return "El titulo debe tener entre 1 y 100 caracteres"

    conexion = conectar()
    cursor = conexion.cursor()

    consulta = """
        INSERT INTO tareas
        (id_asignacion, titulo, descripcion,
         fecha_publicacion, fecha_entrega)

        SELECT
            id_asignacion,
            %s,
            %s,
            %s,
            %s
        FROM asignaciones
        WHERE id_asignacion = %s
        AND id_profesor = %s;
    """

    try:

        cursor.execute(
            consulta,
            (titulo, descripcion, fecha_publicacion,
             fecha_entrega, id_asignacion, id_profesor)
        )

        cantidad = cursor.rowcount

        conexion.commit()

        if cantidad == 1:
            return "Trabajo publicado correctamente"

        return "No tiene permiso para publicar en este curso"

    except Exception as error:

        conexion.rollback()

        return f"Error: {error}"

    finally:

        cursor.close()
        conexion.close()

# Crear una nueva evaluacion
def crear_evaluacion(id_profesor, id_asignacion,
                     id_periodo, id_tipo, titulo,
                     descripcion, fecha):

    conexion = conectar()
    cursor = conexion.cursor()

    consulta = """
        INSERT INTO evaluaciones
        (id_asignacion, id_periodo, id_tipo,
         titulo, descripcion, fecha)

        SELECT
            asignaciones.id_asignacion,
            periodos.id_periodo,
            tipos_evaluacion.id_tipo,
            %s, %s, %s

        FROM asignaciones

        INNER JOIN periodos
            ON asignaciones.id_ciclo = periodos.id_ciclo

        INNER JOIN tipos_evaluacion
            ON tipos_evaluacion.id_tipo = %s

        WHERE asignaciones.id_profesor = %s
        AND asignaciones.id_asignacion = %s
        AND periodos.id_periodo = %s
        AND %s BETWEEN periodos.fecha_inicio
                   AND periodos.fecha_fin;
    """

    try:

        cursor.execute(consulta, (
            titulo,
            descripcion,
            fecha,
            id_tipo,
            id_profesor,
            id_asignacion,
            id_periodo,
            fecha
        ))

        cantidad = cursor.rowcount

        conexion.commit()

        if cantidad == 1:
            return "Evaluacion creada correctamente"

        return "Los datos no coinciden o no tiene permiso"

    except Exception as error:

        conexion.rollback()
        return f"Error: {error}"

    finally:

        cursor.close()
        conexion.close()

# Consultar periodos academicos
def consultar_periodos(anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            periodos.id_periodo,
            periodos.nombre,
            periodos.fecha_inicio,
            periodos.fecha_fin

        FROM periodos

        INNER JOIN ciclos_lectivos
            ON periodos.id_ciclo = ciclos_lectivos.id_ciclo

        WHERE ciclos_lectivos.anio = %s

        ORDER BY periodos.fecha_inicio;
    """

    cursor.execute(consulta, (anio,))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar tipos de evaluacion
def consultar_tipos_evaluacion():

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_tipo, nombre
        FROM tipos_evaluacion;
    """)

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados