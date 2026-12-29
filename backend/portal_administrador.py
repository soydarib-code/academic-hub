from conexion import conectar


def portal_administrador(usuario):

    if usuario["rol"] != "Administrador":
        print("Acceso denegado")
        return

    opcion = ""

    while opcion != "0":

        print("\n===== PORTAL DEL ADMINISTRADOR =====")

        print("1. Consultar usuarios")
        print("2. Consultar estudiantes")
        print("3. Consultar profesores")
        print("4. Estadisticas generales")
        print("0. Cerrar sesion")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "0":

            print("Sesion cerrada")
            break

        consultas = {

            "1": """
                SELECT
                    usuarios.id_usuario,
                    usuarios.correo,
                    roles.nombre AS rol,
                    usuarios.activo
                FROM usuarios
                INNER JOIN roles
                    ON usuarios.id_rol = roles.id_rol;
            """,

            "2": """
                SELECT id_estudiante, nombre, apellido, correo
                FROM estudiantes
                ORDER BY apellido;
            """,

            "3": """
                SELECT id_profesor, nombre, apellido, correo
                FROM profesores
                ORDER BY apellido;
            """,

            "4": """
                SELECT
                    (SELECT COUNT(*) FROM estudiantes)
                        AS estudiantes,
                    (SELECT COUNT(*) FROM profesores)
                        AS profesores,
                    (SELECT COUNT(*) FROM materias)
                        AS materias,
                    (SELECT COUNT(*) FROM cursos)
                        AS cursos,
                    (SELECT COUNT(*) FROM usuarios)
                        AS usuarios;
            """
        }

        if opcion in consultas:

            conexion = conectar()
            cursor = conexion.cursor(dictionary=True)

            try:

                cursor.execute(consultas[opcion])

                resultados = cursor.fetchall()

                for resultado in resultados:
                    print(resultado)

            finally:

                cursor.close()
                conexion.close()

        else:

            print("Opcion incorrecta")