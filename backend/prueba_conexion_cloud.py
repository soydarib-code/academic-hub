from pathlib import Path

from dotenv import load_dotenv


# Ubicacion principal del proyecto

RAIZ = Path(__file__).resolve().parent.parent

archivo_entorno = RAIZ / ".env.cloud"


# Cargar configuracion remota

if not archivo_entorno.is_file():
    raise FileNotFoundError(
        "No se encontro el archivo .env.cloud"
    )

load_dotenv(archivo_entorno, override=True)


from conexion import conectar


# Probar conexion

conexion = None
cursor = None

try:

    conexion = conectar()

    cursor = conexion.cursor()

    print("Conexion con TiDB Cloud correcta")

    cursor.execute("SELECT DATABASE()")

    print("Base de datos:", cursor.fetchone()[0])

    cursor.execute("SELECT VERSION()")

    print("Version:", cursor.fetchone()[0])

    cursor.execute("SHOW TABLES")

    tablas = cursor.fetchall()

    print("\nTablas disponibles:")

    for tabla in tablas:
        print("-", tabla[0])

    print("\nCantidad de tablas:", len(tablas))

    cursor.execute("SELECT COUNT(*) FROM estudiantes")

    print("Estudiantes:", cursor.fetchone()[0])

except Exception as error:

    print("Error de conexion:", error)

finally:

    if cursor is not None:
        cursor.close()

    if conexion is not None:
        conexion.close()