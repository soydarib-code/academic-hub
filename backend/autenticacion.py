from conexion import conectar

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


# Crear una cuenta de usuario
def crear_usuario(correo, contrasena, rol,
                  id_estudiante=None, id_profesor=None):

    if len(contrasena) < 8:
        return "La contraseña debe tener al menos 8 caracteres"

    if rol == "Estudiante":

        if id_estudiante is None or id_profesor is not None:
            return "Datos del estudiante incorrectos"

    elif rol == "Profesor":

        if id_profesor is None or id_estudiante is not None:
            return "Datos del profesor incorrectos"

    elif rol == "Administrador":

        if id_estudiante is not None or id_profesor is not None:
            return "Datos del administrador incorrectos"

    else:

        return "Rol incorrecto"

    contrasena_hash = generate_password_hash(contrasena)

    conexion = conectar()
    cursor = conexion.cursor()

    consulta = """
        INSERT INTO usuarios
        (id_rol, id_estudiante, id_profesor,
         correo, contrasena_hash)

        SELECT
            id_rol, %s, %s, %s, %s

        FROM roles

        WHERE nombre = %s;
    """

    try:

        cursor.execute(consulta, (
            id_estudiante,
            id_profesor,
            correo,
            contrasena_hash,
            rol
        ))

        cantidad = cursor.rowcount

        conexion.commit()

        if cantidad == 1:
            return "Usuario creado correctamente"

        return "El rol no existe"

    except Exception as error:

        conexion.rollback()

        return f"Error: {error}"

    finally:

        cursor.close()
        conexion.close()


# Iniciar sesion
def iniciar_sesion(correo, contrasena):

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT
            usuarios.id_usuario,
            usuarios.id_estudiante,
            usuarios.id_profesor,
            usuarios.correo,
            usuarios.contrasena_hash,
            roles.nombre AS rol

        FROM usuarios

        INNER JOIN roles
            ON usuarios.id_rol = roles.id_rol

        WHERE usuarios.correo = %s
        AND usuarios.activo = TRUE;
    """

    cursor.execute(consulta, (correo,))

    usuario = cursor.fetchone()

    cursor.close()
    conexion.close()

    if usuario is not None:

        if check_password_hash(
            usuario["contrasena_hash"],
            contrasena
        ):

            del usuario["contrasena_hash"]

            return usuario

    return None
