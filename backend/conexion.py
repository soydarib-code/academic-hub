import mysql.connector
import os

from dotenv import load_dotenv
from pathlib import Path

# Ubicacion del archivo .env
ruta = Path(__file__).resolve().parent.parent / ".env"

# Cargar las variables de entorno
load_dotenv(ruta)


# Funcion para conectar con MySQL
def conectar():

    conexion = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conexion