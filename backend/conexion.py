import os
from pathlib import Path

import mysql.connector
import certifi

from dotenv import load_dotenv


# Ubicacion principal del proyecto

RAIZ = Path(__file__).resolve().parent.parent


# Cargar variables de entorno

load_dotenv(RAIZ / ".env")


# Conexion con la base de datos

def conectar():

    entorno = os.getenv("APP_ENV", "development")

    configuracion = {
        "host": os.getenv("DB_HOST", "127.0.0.1"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME", "academic_hub"),
        "charset": "utf8mb4",
        "autocommit": False,
        "connection_timeout": 10
    }

    # Conexion segura con TiDB Cloud

    if entorno == "production" or os.getenv("DB_SSL", "false").lower() == "true":

        configuracion.update({
            "ssl_disabled": False,
            "ssl_ca": certifi.where(),
            "ssl_verify_cert": True,
            "ssl_verify_identity": True,
            "use_pure": True
        })

    return mysql.connector.connect(**configuracion)