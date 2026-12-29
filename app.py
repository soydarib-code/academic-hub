import sys
from pathlib import Path


# Ubicacion principal del proyecto

raiz = Path(__file__).resolve().parent


# Incorporar la carpeta backend

sys.path.insert(0, str(raiz / "backend"))


# Importar la aplicacion Flask existente

from backend.app import app