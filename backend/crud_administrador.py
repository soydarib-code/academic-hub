from conexion import conectar
from administradores import consultar_registros
from datetime import date
from mysql.connector import Error


# ==========================================
# CONFIGURACION DE CAMPOS
# ==========================================

def campo(nombre, etiqueta, tipo="text",
          requerido=True, opciones=None, consulta=None):

    return {
        "nombre": nombre,
        "etiqueta": etiqueta,
        "tipo": tipo,
        "requerido": requerido,
        "opciones": opciones,
        "consulta": consulta
    }


# ==========================================
# CONFIGURACION DE TABLAS
# ==========================================

MODULOS = {

    "estudiantes": {
        "titulo": "Estudiantes",
        "tabla": "estudiantes",
        "id": "id_estudiante",
        "campos": [
            campo("nombre", "Nombre"),
            campo("apellido", "Apellido"),
            campo("fecha_nacimiento", "Fecha de nacimiento", "date"),
            campo("correo", "Correo electronico", "email")
        ]
    },

    "profesores": {
        "titulo": "Profesores",
        "tabla": "profesores",
        "id": "id_profesor",
        "campos": [
            campo("nombre", "Nombre"),
            campo("apellido", "Apellido"),
            campo("correo", "Correo electronico", "email")
        ]
    },

    "materias": {
        "titulo": "Materias",
        "tabla": "materias",
        "id": "id_materia",
        "campos": [
            campo("nombre", "Nombre de la materia"),
            campo("descripcion", "Descripcion", "textarea", False)
        ]
    },

    "especialidades": {
        "titulo": "Especialidades",
        "tabla": "especialidades",
        "id": "id_especialidad",
        "campos": [
            campo("nombre", "Nombre de la especialidad"),
            campo("descripcion", "Descripcion", "textarea", False)
        ]
    },

    "cursos": {
        "titulo": "Cursos",
        "tabla": "cursos",
        "id": "id_curso",
        "campos": [
            campo("anio", "Año del curso", "number"),
            campo("division", "Division"),

            campo(
                "id_especialidad",
                "Especialidad",
                "select",
                False,
                consulta="""
                    SELECT id_especialidad AS valor,
                           nombre AS etiqueta
                    FROM especialidades
                    ORDER BY nombre
                """
            )
        ]
    },

    "ciclos": {
        "titulo": "Ciclos lectivos",
        "tabla": "ciclos_lectivos",
        "id": "id_ciclo",
        "campos": [
            campo("anio", "Año lectivo", "number"),
            campo("fecha_inicio", "Fecha de inicio", "date"),
            campo("fecha_fin", "Fecha de finalizacion", "date")
        ]
    },

    "periodos": {
        "titulo": "Periodos academicos",
        "tabla": "periodos",
        "id": "id_periodo",
        "campos": [

            campo(
                "id_ciclo",
                "Ciclo lectivo",
                "select",
                consulta="""
                    SELECT id_ciclo AS valor,
                           anio AS etiqueta
                    FROM ciclos_lectivos
                    ORDER BY anio DESC
                """
            ),

            campo("nombre", "Nombre del periodo"),
            campo("fecha_inicio", "Fecha de inicio", "date"),
            campo("fecha_fin", "Fecha de finalizacion", "date")
        ]
    },

    "inscripciones": {
        "titulo": "Inscripciones",
        "tabla": "inscripciones",
        "id": "id_inscripcion",
        "campos": [

            campo(
                "id_estudiante",
                "Estudiante",
                "select",
                consulta="""
                    SELECT id_estudiante AS valor,
                           CONCAT(apellido, ', ', nombre) AS etiqueta
                    FROM estudiantes
                    ORDER BY apellido, nombre
                """
            ),

            campo(
                "id_curso",
                "Curso",
                "select",
                consulta="""
                    SELECT id_curso AS valor,
                           CONCAT(anio, '° ', division) AS etiqueta
                    FROM cursos
                    ORDER BY anio, division
                """
            ),

            campo(
                "id_ciclo",
                "Ciclo lectivo",
                "select",
                consulta="""
                    SELECT id_ciclo AS valor,
                           anio AS etiqueta
                    FROM ciclos_lectivos
                    ORDER BY anio DESC
                """
            ),

            campo(
                "fecha_inscripcion",
                "Fecha de inscripcion",
                "date"
            )
        ]
    },

    "asignaciones": {
        "titulo": "Asignaciones",
        "tabla": "asignaciones",
        "id": "id_asignacion",
        "campos": [

            campo(
                "id_profesor",
                "Profesor",
                "select",
                consulta="""
                    SELECT id_profesor AS valor,
                           CONCAT(apellido, ', ', nombre) AS etiqueta
                    FROM profesores
                    ORDER BY apellido, nombre
                """
            ),

            campo(
                "id_materia",
                "Materia",
                "select",
                consulta="""
                    SELECT id_materia AS valor,
                           nombre AS etiqueta
                    FROM materias
                    ORDER BY nombre
                """
            ),

            campo(
                "id_curso",
                "Curso",
                "select",
                consulta="""
                    SELECT id_curso AS valor,
                           CONCAT(anio, '° ', division) AS etiqueta
                    FROM cursos
                    ORDER BY anio, division
                """
            ),

            campo(
                "id_ciclo",
                "Ciclo lectivo",
                "select",
                consulta="""
                    SELECT id_ciclo AS valor,
                           anio AS etiqueta
                    FROM ciclos_lectivos
                    ORDER BY anio DESC
                """
            )
        ]
    }

}


# ==========================================
# OBTENER CONFIGURACION
# ==========================================

def obtener_modulo(seccion):

    return MODULOS.get(seccion)


# ==========================================
# PREPARAR CAMPOS DEL FORMULARIO
# ==========================================

def obtener_campos(seccion):

    modulo = MODULOS[seccion]

    campos = []

    for original in modulo["campos"]:

        nuevo_campo = original.copy()

        if nuevo_campo["consulta"]:

            nuevo_campo["opciones"] = consultar_registros(
                nuevo_campo["consulta"]
            )

        campos.append(nuevo_campo)

    return campos


# ==========================================
# CONSULTAR UN REGISTRO
# ==========================================

def obtener_registro(seccion, id_registro):

    modulo = MODULOS[seccion]

    consulta = f"""
        SELECT *
        FROM {modulo["tabla"]}
        WHERE {modulo["id"]} = %s
    """

    resultados = consultar_registros(
        consulta,
        (id_registro,)
    )

    if resultados:

        return resultados[0]

    return None


# ==========================================
# VALIDAR DATOS
# ==========================================

def validar_datos(seccion, formulario):

    campos = obtener_campos(seccion)

    datos = {}

    for elemento in campos:

        nombre = elemento["nombre"]

        valor = formulario.get(nombre, "").strip()

        if not valor:

            if elemento["requerido"]:

                raise ValueError(
                    f"El campo {elemento['etiqueta']} es obligatorio"
                )

            datos[nombre] = None
            continue

        tipo = elemento["tipo"]

        if tipo == "number":

            valor = int(valor)

            if seccion == "cursos" and not 1 <= valor <= 7:

                raise ValueError("El año del curso no es valido")

            if seccion == "ciclos" and not 1900 <= valor <= 2100:

                raise ValueError("El ciclo lectivo no es valido")

        elif tipo == "date":

            valor = date.fromisoformat(valor)

        elif tipo == "email":

            if "@" not in valor or len(valor) > 254:

                raise ValueError("El correo no es valido")

        elif tipo == "select":

            opciones = elemento["opciones"] or []

            valores = {
                str(opcion["valor"])
                for opcion in opciones
            }

            if valor not in valores:

                raise ValueError("La opcion seleccionada no es valida")

            valor = int(valor)

        datos[nombre] = valor

    if "fecha_inicio" in datos and "fecha_fin" in datos:

        if datos["fecha_inicio"] > datos["fecha_fin"]:

            raise ValueError(
                "La fecha de inicio debe ser anterior a la fecha final"
            )

    if seccion == "estudiantes":

        if datos["fecha_nacimiento"] > date.today():

            raise ValueError(
                "La fecha de nacimiento no puede ser futura"
            )

    if seccion == "periodos":

        ciclo = obtener_registro("ciclos", datos["id_ciclo"])

        if (
            ciclo is None
            or datos["fecha_inicio"] < ciclo["fecha_inicio"]
            or datos["fecha_fin"] > ciclo["fecha_fin"]
        ):

            raise ValueError(
                "El periodo debe estar dentro del ciclo lectivo"
            )

    return datos


# ==========================================
# CREAR REGISTRO
# ==========================================

def crear_registro(seccion, formulario):

    modulo = MODULOS[seccion]

    datos = validar_datos(seccion, formulario)

    columnas = ", ".join(datos.keys())

    marcadores = ", ".join(
        ["%s"] * len(datos)
    )

    consulta = f"""
        INSERT INTO {modulo["tabla"]}
        ({columnas})
        VALUES ({marcadores})
    """

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute(
            consulta,
            tuple(datos.values())
        )

        conexion.commit()

        return "Registro creado correctamente"

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo crear el registro. "
            "Comproba los datos y los registros duplicados."
        )

    finally:

        cursor.close()
        conexion.close()


# ==========================================
# MODIFICAR REGISTRO
# ==========================================

def editar_registro(seccion, id_registro, formulario):

    modulo = MODULOS[seccion]

    anterior = obtener_registro(seccion, id_registro)

    if anterior is None:

        raise ValueError("El registro no existe")

    datos = validar_datos(seccion, formulario)

    # Proteger las relaciones del historial academico

    campos_protegidos = {

        "inscripciones": [
            "id_estudiante",
            "id_curso",
            "id_ciclo"
        ],

        "asignaciones": [
            "id_materia",
            "id_curso",
            "id_ciclo"
        ],

        "periodos": [
            "id_ciclo"
        ],

        "ciclos": [
            "anio",
            "fecha_inicio",
            "fecha_fin"
        ],

        "cursos": [
            "anio",
            "division",
            "id_especialidad"
        ]
    }

    for nombre in campos_protegidos.get(seccion, []):

        if datos[nombre] != anterior[nombre]:

            raise ValueError(
                "No se puede modificar una relacion "
                "o calendario academico existente"
            )

    if seccion == "periodos":

        if (
            datos["fecha_inicio"] != anterior["fecha_inicio"]
            or datos["fecha_fin"] != anterior["fecha_fin"]
        ):

            raise ValueError(
                "No se pueden modificar las fechas "
                "de un periodo existente"
            )

    # Las asignaciones existentes conservan su profesor
    # para proteger la autoria de los registros academicos.

    if seccion == "asignaciones":

        if datos["id_profesor"] != anterior["id_profesor"]:

            raise ValueError(
                "No se puede reasignar un profesor "
                "desde este formulario"
            )

    cambios = ", ".join(
        f"{nombre} = %s" for nombre in datos
    )

    consulta = f"""
        UPDATE {modulo["tabla"]}
        SET {cambios}
        WHERE {modulo["id"]} = %s
    """

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute(
            consulta,
            tuple(datos.values()) + (id_registro,)
        )

        conexion.commit()

        return "Registro actualizado correctamente"

    except Error:

        conexion.rollback()

        raise ValueError(
            "No se pudo actualizar el registro"
        )

    finally:

        cursor.close()
        conexion.close()