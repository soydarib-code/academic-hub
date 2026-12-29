from pathlib import Path
from getpass import getpass

import os

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash


# Configuracion del entorno remoto

RAIZ = Path(__file__).resolve().parent.parent

archivo_entorno = RAIZ / ".env.cloud"

if not archivo_entorno.is_file():
    raise FileNotFoundError(
        "No se encontro el archivo .env.cloud"
    )

load_dotenv(archivo_entorno, override=True)


# Evitar operaciones accidentales en MySQL local

if not os.getenv("DB_HOST", "").endswith(".tidbcloud.com"):
    raise RuntimeError(
        "Este archivo solo puede utilizarse con TiDB Cloud"
    )

if os.getenv("DB_SSL", "").lower() != "true":
    raise RuntimeError(
        "La conexion remota debe utilizar SSL"
    )


from conexion import conectar


# Usuarios de demostracion

usuarios = [
    {
        "correo": "demo.estudiante@example.com",
        "rol": "Estudiante",
        "id_estudiante": 1,
        "id_profesor": None
    },
    {
        "correo": "demo.profesor@example.com",
        "rol": "Profesor",
        "id_estudiante": None,
        "id_profesor": 1
    },
    {
        "correo": "demo.admin@example.com",
        "rol": "Administrador",
        "id_estudiante": None,
        "id_profesor": None
    }
]


# Solicitar contrasenas

def solicitar_contrasena(correo):

    while True:

        print("\nCuenta:", correo)

        contrasena = getpass("Nueva contrasena: ")

        confirmacion = getpass("Confirmar contrasena: ")

        if not 12 <= len(contrasena) <= 128:

            print("Debe tener entre 12 y 128 caracteres.")

        elif not contrasena.strip():

            print("La contrasena no puede estar vacia.")

        elif contrasena != confirmacion:

            print("Las contrasenas no coinciden.")

        else:

            return contrasena


# Crear las cuentas

def crear_usuarios():

    conexion = None
    cursor = None

    try:

        conexion = conectar()

        cursor = conexion.cursor(dictionary=True)

        print("Conexion con TiDB Cloud correcta")

        for usuario in usuarios:

            cursor.execute(
                """
                SELECT id_usuario
                FROM usuarios
                WHERE correo = %s
                """,
                (usuario["correo"],)
            )

            existente = cursor.fetchone()

            if existente:

                print(
                    "\nLa cuenta ya existe:",
                    usuario["correo"]
                )

                continue

            cursor.execute(
                """
                SELECT id_rol
                FROM roles
                WHERE nombre = %s
                """,
                (usuario["rol"],)
            )

            rol = cursor.fetchone()

            if not rol:

                raise ValueError(
                    "No existe el rol " + usuario["rol"]
                )

            contrasena = solicitar_contrasena(
                usuario["correo"]
            )

            contrasena_hash = generate_password_hash(
                contrasena
            )

            cursor.execute(
                """
                INSERT INTO usuarios (
                    id_rol,
                    id_estudiante,
                    id_profesor,
                    correo,
                    contrasena_hash,
                    activo
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    rol["id_rol"],
                    usuario["id_estudiante"],
                    usuario["id_profesor"],
                    usuario["correo"],
                    contrasena_hash,
                    True
                )
            )

            print(
                "Cuenta preparada:",
                usuario["correo"]
            )

        conexion.commit()

        print("\nUsuarios guardados correctamente.")

    except Exception as error:

        if conexion is not None:
            conexion.rollback()

        print("\nError:", error)

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()


if __name__ == "__main__":

    crear_usuarios()