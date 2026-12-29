from conexion import conectar


# ==========================================
# CONSULTAS GENERALES
# ==========================================

def consultar_registros(consulta, parametros=()):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    try:

        cursor.execute(consulta, parametros)

        return cursor.fetchall()

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# ESTADISTICAS GENERALES
# ==========================================

def consultar_estadisticas():

    consulta = """
        SELECT
            (SELECT COUNT(*) FROM estudiantes) AS estudiantes,
            (SELECT COUNT(*) FROM profesores) AS profesores,
            (SELECT COUNT(*) FROM materias) AS materias,
            (SELECT COUNT(*) FROM cursos) AS cursos,
            (SELECT COUNT(*) FROM usuarios) AS usuarios,
            (SELECT COUNT(*) FROM inscripciones) AS inscripciones,
            (SELECT COUNT(*) FROM evaluaciones) AS evaluaciones,
            (SELECT COUNT(*) FROM calificaciones) AS calificaciones;
    """

    return consultar_registros(consulta)[0]


# ==========================================
# USUARIOS
# ==========================================

def consultar_usuarios():

    consulta = """
        SELECT
            usuarios.id_usuario,
            usuarios.correo,
            roles.nombre AS rol,
            usuarios.activo
        FROM usuarios
        INNER JOIN roles
            ON usuarios.id_rol = roles.id_rol
        ORDER BY usuarios.id_usuario;
    """

    return consultar_registros(consulta)


def cambiar_estado_usuario(id_usuario, id_administrador):

    if id_usuario == id_administrador:

        return "No podes desactivar tu propia cuenta"

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute("""
            UPDATE usuarios
            SET activo = NOT activo
            WHERE id_usuario = %s
        """, (id_usuario,))

        if cursor.rowcount == 0:

            return "El usuario no existe"

        conexion.commit()

        return "Estado del usuario actualizado correctamente"

    except Exception:

        conexion.rollback()

        return "No se pudo actualizar el usuario"

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# ESTUDIANTES
# ==========================================

def consultar_estudiantes():

    consulta = """
        SELECT
            id_estudiante,
            nombre,
            apellido,
            fecha_nacimiento,
            correo
        FROM estudiantes
        ORDER BY apellido, nombre;
    """

    return consultar_registros(consulta)


# ==========================================
# PROFESORES
# ==========================================

def consultar_profesores():

    consulta = """
        SELECT
            id_profesor,
            nombre,
            apellido,
            correo
        FROM profesores
        ORDER BY apellido, nombre;
    """

    return consultar_registros(consulta)


# ==========================================
# MATERIAS
# ==========================================

def consultar_materias():

    consulta = """
        SELECT
            id_materia,
            nombre,
            descripcion
        FROM materias
        ORDER BY nombre;
    """

    return consultar_registros(consulta)


# ==========================================
# CURSOS
# ==========================================

def consultar_cursos():

    consulta = """
        SELECT
            cursos.id_curso,
            cursos.anio,
            cursos.division,
            especialidades.nombre AS especialidad
        FROM cursos
        LEFT JOIN especialidades
            ON cursos.id_especialidad =
               especialidades.id_especialidad
        ORDER BY cursos.anio, cursos.division;
    """

    return consultar_registros(consulta)


# ==========================================
# INSCRIPCIONES
# ==========================================

def consultar_inscripciones():

    consulta = """
        SELECT
            inscripciones.id_inscripcion,
            estudiantes.nombre,
            estudiantes.apellido,
            cursos.anio AS curso,
            cursos.division,
            ciclos_lectivos.anio AS ciclo,
            inscripciones.fecha_inscripcion,
            inscripciones.estado
        FROM inscripciones
        INNER JOIN estudiantes
            ON inscripciones.id_estudiante =
               estudiantes.id_estudiante
        INNER JOIN cursos
            ON inscripciones.id_curso =
               cursos.id_curso
        INNER JOIN ciclos_lectivos
            ON inscripciones.id_ciclo =
               ciclos_lectivos.id_ciclo
        ORDER BY ciclos_lectivos.anio DESC,
                 estudiantes.apellido;
    """

    return consultar_registros(consulta)


# ==========================================
# ASIGNACIONES
# ==========================================

def consultar_asignaciones_generales():

    consulta = """
        SELECT
            asignaciones.id_asignacion,
            profesores.nombre,
            profesores.apellido,
            materias.nombre AS materia,
            cursos.anio AS curso,
            cursos.division,
            ciclos_lectivos.anio AS ciclo
        FROM asignaciones
        INNER JOIN profesores
            ON asignaciones.id_profesor =
               profesores.id_profesor
        INNER JOIN materias
            ON asignaciones.id_materia =
               materias.id_materia
        INNER JOIN cursos
            ON asignaciones.id_curso =
               cursos.id_curso
        INNER JOIN ciclos_lectivos
            ON asignaciones.id_ciclo =
               ciclos_lectivos.id_ciclo
        ORDER BY ciclos_lectivos.anio DESC,
                 profesores.apellido;
    """

    return consultar_registros(consulta)


# ==========================================
# CICLOS LECTIVOS
# ==========================================

def consultar_ciclos():

    consulta = """
        SELECT
            id_ciclo,
            anio,
            fecha_inicio,
            fecha_fin
        FROM ciclos_lectivos
        ORDER BY anio DESC;
    """

    return consultar_registros(consulta)


# ==========================================
# PERIODOS ACADEMICOS
# ==========================================

def consultar_periodos_generales():

    consulta = """
        SELECT
            periodos.id_periodo,
            ciclos_lectivos.anio AS ciclo,
            periodos.nombre,
            periodos.fecha_inicio,
            periodos.fecha_fin
        FROM periodos
        INNER JOIN ciclos_lectivos
            ON periodos.id_ciclo =
               ciclos_lectivos.id_ciclo
        ORDER BY ciclos_lectivos.anio DESC,
                 periodos.fecha_inicio;
    """

    return consultar_registros(consulta)