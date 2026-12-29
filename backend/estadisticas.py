from administradores import consultar_registros


# ==========================================
# FILTROS SEGUN EL ROL
# ==========================================

def obtener_filtro(rol, identificador, anio):

    condiciones = ["cl.anio = %s"]

    parametros = [anio]

    if rol == "Estudiante":

        condiciones.append("i.id_estudiante = %s")

        parametros.append(identificador)

    elif rol == "Profesor":

        condiciones.append("a.id_profesor = %s")

        parametros.append(identificador)

    elif rol != "Administrador":

        raise ValueError("Rol no permitido")

    return " AND ".join(condiciones), tuple(parametros)


# ==========================================
# CALIFICACIONES
# ==========================================

def estadisticas_calificaciones(rol, identificador, anio):

    filtro, parametros = obtener_filtro(
        rol, identificador, anio
    )

    base = """
        FROM calificaciones ca

        INNER JOIN evaluaciones ev
            ON ca.id_evaluacion = ev.id_evaluacion

        INNER JOIN asignaciones a
            ON ev.id_asignacion = a.id_asignacion

        INNER JOIN inscripciones i
            ON ca.id_inscripcion = i.id_inscripcion
            AND i.id_curso = a.id_curso
            AND i.id_ciclo = a.id_ciclo

        INNER JOIN materias m
            ON a.id_materia = m.id_materia

        INNER JOIN cursos c
            ON a.id_curso = c.id_curso

        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo

        WHERE
    """ + filtro

    resumen = consultar_registros("""
        SELECT
            COUNT(*) AS total,
            ROUND(AVG(ca.nota), 2) AS promedio,
            SUM(CASE WHEN ca.nota >= 6 THEN 1 ELSE 0 END)
                AS aprobadas,
            SUM(CASE WHEN ca.nota < 6 THEN 1 ELSE 0 END)
                AS desaprobadas
    """ + base, parametros)[0]

    materias = consultar_registros("""
        SELECT
            m.nombre AS etiqueta,
            ROUND(AVG(ca.nota), 2) AS valor
    """ + base + """
        GROUP BY m.id_materia, m.nombre
        ORDER BY valor DESC
    """, parametros)

    evolucion = consultar_registros("""
        SELECT
            DATE_FORMAT(ev.fecha, '%Y-%m') AS etiqueta,
            ROUND(AVG(ca.nota), 2) AS valor
    """ + base + """
        GROUP BY DATE_FORMAT(ev.fecha, '%Y-%m')
        ORDER BY etiqueta
    """, parametros)

    cursos = []

    if rol != "Estudiante":

        cursos = consultar_registros("""
            SELECT
                CONCAT(c.anio, '° ', c.division) AS etiqueta,
                ROUND(AVG(ca.nota), 2) AS valor
        """ + base + """
            GROUP BY c.id_curso, c.anio, c.division
            ORDER BY c.anio, c.division
        """, parametros)

    return {
        "total": int(resumen["total"] or 0),

        "promedio": (
            float(resumen["promedio"])
            if resumen["promedio"] is not None
            else None
        ),

        "aprobadas": int(resumen["aprobadas"] or 0),

        "desaprobadas": int(resumen["desaprobadas"] or 0),

        "materias": materias,

        "evolucion": evolucion,

        "cursos": cursos
    }


# ==========================================
# ASISTENCIAS
# ==========================================

def estadisticas_asistencias(rol, identificador, anio):

    consulta = """
        SELECT
            asi.estado AS etiqueta,
            COUNT(*) AS valor

        FROM asistencias asi

        INNER JOIN inscripciones i
            ON asi.id_inscripcion = i.id_inscripcion

        INNER JOIN ciclos_lectivos cl
            ON i.id_ciclo = cl.id_ciclo

        WHERE cl.anio = %s
    """

    parametros = [anio]

    if rol == "Estudiante":

        consulta += " AND i.id_estudiante = %s"

        parametros.append(identificador)

    elif rol == "Profesor":

        consulta += """
            AND EXISTS (
                SELECT 1
                FROM asignaciones a
                WHERE a.id_curso = i.id_curso
                AND a.id_ciclo = i.id_ciclo
                AND a.id_profesor = %s
            )
        """

        parametros.append(identificador)

    consulta += " GROUP BY asi.estado"

    registros = consultar_registros(
        consulta, tuple(parametros)
    )

    estados = {
        "Presente": 0,
        "Ausente": 0,
        "Tarde": 0,
        "Justificado": 0
    }

    for registro in registros:

        estados[registro["etiqueta"]] = int(
            registro["valor"]
        )

    total = sum(estados.values())

    porcentaje = None

    if total > 0:

        porcentaje = round(
            (
                estados.get("Presente", 0)
                + estados.get("Tarde", 0)
            ) / total * 100,
            2
        )

    return {
        "total": total,

        "porcentaje": porcentaje,

        "distribucion": [
            {
                "etiqueta": estado,
                "valor": cantidad
            }

            for estado, cantidad in estados.items()
        ]
    }


# ==========================================
# TRABAJOS PRACTICOS
# ==========================================

def estadisticas_trabajos(rol, identificador, anio):

    filtro, parametros = obtener_filtro(
        rol, identificador, anio
    )

    registros = consultar_registros("""
        SELECT
            CASE

                WHEN MAX(e.fecha_revision) IS NOT NULL
                    THEN 'Revisado'

                WHEN MAX(
                    CASE
                        WHEN e.enlace IS NOT NULL
                        AND TRIM(e.enlace) <> ''
                        THEN 1
                        ELSE 0
                    END
                ) = 1
                    THEN 'Entregado'

                ELSE 'Pendiente'

            END AS estado_visual

        FROM tareas t

        INNER JOIN asignaciones a
            ON t.id_asignacion = a.id_asignacion

        INNER JOIN inscripciones i
            ON i.id_curso = a.id_curso
            AND i.id_ciclo = a.id_ciclo

        INNER JOIN ciclos_lectivos cl
            ON a.id_ciclo = cl.id_ciclo

        LEFT JOIN entregas e
            ON e.id_tarea = t.id_tarea
            AND e.id_inscripcion = i.id_inscripcion

        WHERE t.fecha_publicacion <= NOW()

        AND
    """ + filtro + """

        GROUP BY t.id_tarea, i.id_inscripcion

    """, parametros)

    estados = {
        "Pendiente": 0,
        "Entregado": 0,
        "Revisado": 0
    }

    for registro in registros:

        estados[registro["estado_visual"]] += 1

    return {
        "total": sum(estados.values()),

        "pendientes": estados["Pendiente"],

        "entregados": estados["Entregado"],

        "revisados": estados["Revisado"],

        "distribucion": [
            {
                "etiqueta": estado,
                "valor": cantidad
            }

            for estado, cantidad in estados.items()
        ]
    }


# ==========================================
# ESTADISTICAS INSTITUCIONALES
# ==========================================

def estadisticas_institucionales(anio):

    especialidades = consultar_registros("""
        SELECT
            COALESCE(
                esp.nombre,
                'Sin especialidad'
            ) AS etiqueta,

            COUNT(DISTINCT i.id_estudiante) AS valor

        FROM inscripciones i

        INNER JOIN cursos c
            ON i.id_curso = c.id_curso

        LEFT JOIN especialidades esp
            ON c.id_especialidad = esp.id_especialidad

        INNER JOIN ciclos_lectivos cl
            ON i.id_ciclo = cl.id_ciclo

        WHERE cl.anio = %s

        GROUP BY esp.id_especialidad, esp.nombre

        ORDER BY valor DESC

    """, (anio,))

    inscripciones = consultar_registros("""
        SELECT
            CAST(cl.anio AS CHAR) AS etiqueta,
            COUNT(i.id_inscripcion) AS valor

        FROM ciclos_lectivos cl

        LEFT JOIN inscripciones i
            ON cl.id_ciclo = i.id_ciclo

        GROUP BY cl.anio

        ORDER BY cl.anio
    """)

    return {
        "especialidades": especialidades,
        "inscripciones": inscripciones
    }


# ==========================================
# PREPARAR DATOS PARA JAVASCRIPT
# ==========================================

def preparar_grafico(registros):

    return {
        "etiquetas": [
            str(registro["etiqueta"])
            for registro in registros
        ],

        "valores": [
            float(registro["valor"] or 0)
            for registro in registros
        ]
    }


# ==========================================
# GENERAR PANEL COMPLETO
# ==========================================

def obtener_estadisticas(rol, identificador, anio):

    calificaciones = estadisticas_calificaciones(
        rol, identificador, anio
    )

    asistencias = estadisticas_asistencias(
        rol, identificador, anio
    )

    trabajos = estadisticas_trabajos(
        rol, identificador, anio
    )

    graficos = {

        "materias": preparar_grafico(
            calificaciones["materias"]
        ),

        "evolucion": preparar_grafico(
            calificaciones["evolucion"]
        ),

        "asistencias": preparar_grafico(
            asistencias["distribucion"]
        ),

        "trabajos": preparar_grafico(
            trabajos["distribucion"]
        ),

        "cursos": preparar_grafico(
            calificaciones["cursos"]
        ),

        "aprobacion": {
            "etiquetas": [
                "Aprobadas",
                "Desaprobadas"
            ],

            "valores": [
                calificaciones["aprobadas"],
                calificaciones["desaprobadas"]
            ]
        }
    }

    if rol == "Administrador":

        institucionales = estadisticas_institucionales(
            anio
        )

        graficos["especialidades"] = preparar_grafico(
            institucionales["especialidades"]
        )

        graficos["inscripciones"] = preparar_grafico(
            institucionales["inscripciones"]
        )

    return {
        "calificaciones": calificaciones,
        "asistencias": asistencias,
        "trabajos": trabajos,
        "graficos": graficos
    }