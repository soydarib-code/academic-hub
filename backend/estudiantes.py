from conexion import conectar


# Consultar datos personales del estudiante
def consultar_estudiante(id_estudiante):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT id_estudiante, nombre, apellido, correo
        FROM estudiantes
        WHERE id_estudiante = %s;
    """

    cursor.execute(consulta, (id_estudiante,))

    resultado = cursor.fetchone()

    cursor.close()
    conexion.close()

    return resultado


# Consultar calificaciones del estudiante
def consultar_notas(id_estudiante):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            materias.nombre AS materia,
            evaluaciones.titulo AS evaluacion,
            calificaciones.nota,
            evaluaciones.fecha
        FROM calificaciones
        INNER JOIN inscripciones
            ON calificaciones.id_inscripcion =
               inscripciones.id_inscripcion
        INNER JOIN evaluaciones
            ON calificaciones.id_evaluacion =
               evaluaciones.id_evaluacion
        INNER JOIN asignaciones
            ON evaluaciones.id_asignacion =
               asignaciones.id_asignacion
        INNER JOIN materias
            ON asignaciones.id_materia =
               materias.id_materia
        WHERE inscripciones.id_estudiante = %s
        ORDER BY evaluaciones.fecha DESC;
    """

    cursor.execute(consulta, (id_estudiante,))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados


# Consultar promedio por materia
def consultar_promedios(id_estudiante):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            materias.nombre AS materia,
            ROUND(AVG(calificaciones.nota), 2) AS promedio
        FROM calificaciones
        INNER JOIN inscripciones
            ON calificaciones.id_inscripcion =
               inscripciones.id_inscripcion
        INNER JOIN evaluaciones
            ON calificaciones.id_evaluacion =
               evaluaciones.id_evaluacion
        INNER JOIN asignaciones
            ON evaluaciones.id_asignacion =
               asignaciones.id_asignacion
        INNER JOIN materias
            ON asignaciones.id_materia =
               materias.id_materia
        WHERE inscripciones.id_estudiante = %s
        GROUP BY materias.id_materia, materias.nombre;
    """

    cursor.execute(consulta, (id_estudiante,))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar horarios del estudiante
def consultar_horarios(id_estudiante, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            materias.nombre AS materia,
            profesores.nombre AS profesor,
            profesores.apellido,
            horarios.dia,
            horarios.hora_inicio,
            horarios.hora_fin,
            horarios.aula
        FROM inscripciones
        INNER JOIN asignaciones
            ON inscripciones.id_curso = asignaciones.id_curso
            AND inscripciones.id_ciclo = asignaciones.id_ciclo
        INNER JOIN horarios
            ON asignaciones.id_asignacion = horarios.id_asignacion
        INNER JOIN materias
            ON asignaciones.id_materia = materias.id_materia
        INNER JOIN profesores
            ON asignaciones.id_profesor = profesores.id_profesor
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo = ciclos_lectivos.id_ciclo
        WHERE inscripciones.id_estudiante = %s
        AND ciclos_lectivos.anio = %s
        ORDER BY horarios.dia, horarios.hora_inicio;
    """

    cursor.execute(consulta, (id_estudiante, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar asistencias del estudiante
def consultar_asistencias(id_estudiante, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            asistencias.fecha,
            asistencias.estado,
            asistencias.observaciones
        FROM asistencias
        INNER JOIN inscripciones
            ON asistencias.id_inscripcion =
               inscripciones.id_inscripcion
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo = ciclos_lectivos.id_ciclo
        WHERE inscripciones.id_estudiante = %s
        AND ciclos_lectivos.anio = %s
        ORDER BY asistencias.fecha DESC;
    """

    cursor.execute(consulta, (id_estudiante, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar resumen de asistencias
def resumen_asistencias(id_estudiante, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            asistencias.estado,
            COUNT(*) AS cantidad
        FROM asistencias
        INNER JOIN inscripciones
            ON asistencias.id_inscripcion =
               inscripciones.id_inscripcion
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo = ciclos_lectivos.id_ciclo
        WHERE inscripciones.id_estudiante = %s
        AND ciclos_lectivos.anio = %s
        GROUP BY asistencias.estado;
    """

    cursor.execute(consulta, (id_estudiante, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar trabajos practicos
def consultar_trabajos(id_estudiante, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            materias.nombre AS materia,
            tareas.titulo,
            tareas.descripcion,
            tareas.fecha_publicacion,
            tareas.fecha_entrega,
            COALESCE(entregas.estado, 'Pendiente') AS estado
        FROM inscripciones
        INNER JOIN asignaciones
            ON inscripciones.id_curso = asignaciones.id_curso
            AND inscripciones.id_ciclo = asignaciones.id_ciclo
        INNER JOIN tareas
            ON asignaciones.id_asignacion = tareas.id_asignacion
        INNER JOIN materias
            ON asignaciones.id_materia = materias.id_materia
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo = ciclos_lectivos.id_ciclo
        LEFT JOIN entregas
            ON tareas.id_tarea = entregas.id_tarea
            AND inscripciones.id_inscripcion =
                entregas.id_inscripcion
        WHERE inscripciones.id_estudiante = %s
        AND ciclos_lectivos.anio = %s
        ORDER BY tareas.fecha_entrega;
    """

    cursor.execute(consulta, (id_estudiante, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados

# Consultar evaluaciones
def consultar_evaluaciones(id_estudiante, anio):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            materias.nombre AS materia,
            evaluaciones.titulo,
            evaluaciones.descripcion,
            evaluaciones.fecha,
            tipos_evaluacion.nombre AS tipo
        FROM inscripciones
        INNER JOIN asignaciones
            ON inscripciones.id_curso = asignaciones.id_curso
            AND inscripciones.id_ciclo = asignaciones.id_ciclo
        INNER JOIN evaluaciones
            ON asignaciones.id_asignacion =
               evaluaciones.id_asignacion
        INNER JOIN materias
            ON asignaciones.id_materia = materias.id_materia
        INNER JOIN tipos_evaluacion
            ON evaluaciones.id_tipo = tipos_evaluacion.id_tipo
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo = ciclos_lectivos.id_ciclo
        WHERE inscripciones.id_estudiante = %s
        AND ciclos_lectivos.anio = %s
        ORDER BY evaluaciones.fecha;
    """

    cursor.execute(consulta, (id_estudiante, anio))

    resultados = cursor.fetchall()

    cursor.close()
    conexion.close()

    return resultados