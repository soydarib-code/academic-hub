from pathlib import Path
import shutil
import re


raiz = Path(__file__).resolve().parent.parent

respaldos = raiz / "respaldos_diseno"


# ==========================================
# PALETA ANTERIOR Y NUEVA PALETA
# ==========================================

colores = {

    "#7951b3": "#3D5D91",
    "#302440": "#6C0820",
    "#f5f1fc": "#F2DCDB",
    "#eee5fa": "#F2DCDB",
    "#ece5f5": "#F8E9EB",
    "#e9dff8": "#F2DCDB",
    "#a78bd4": "#5A86CB",
    "#c6b0e8": "#F2AEBC",
    "#bda2e8": "#F2AEBC",
    "#b99cde": "#F2AEBC",
    "#d8c9ef": "#F2DCDB",
    "#e4dbee": "#E5C9CE",
    "#cfc4dd": "#E5C9CE",
    "#ddd0ed": "#E5C9CE",
    "#70617f": "#695960",
    "#57476a": "#A34E60",
    "#5273b9": "#3D5D91",
    "#365a9e": "#3D5D91"

}


# ==========================================
# ARCHIVOS A ACTUALIZAR
# ==========================================

archivos = [

    raiz / "frontend" / "static" / "css" / "estilos.css",

    raiz / "frontend" / "static" / "js" / "estadisticas.js",

    raiz / "frontend" / "static" / "js" / "asistencias.js",

    raiz / "frontend" / "static" / "js" / "entregas.js",

    raiz / "frontend" / "static" / "js" / "perfil.js"

]


# ==========================================
# REEMPLAZAR COLORES
# ==========================================

patron = re.compile(

    "(?<![0-9a-fA-F])("

    + "|".join(
        re.escape(color)
        for color in colores
    )

    + ")(?![0-9a-fA-F])",

    re.IGNORECASE

)


for archivo in archivos:

    if not archivo.is_file():

        print(f"No encontrado: {archivo.name}")

        continue

    original = archivo.read_text(
        encoding="utf-8"
    )

    nuevo = patron.sub(

        lambda coincidencia:
            colores[coincidencia.group(0).lower()],

        original

    )

    nuevo = re.sub(
        r"rgba\(\s*48\s*,\s*36\s*,\s*64\s*,",
        "rgba(108, 8, 32,",
        nuevo
    )

    nuevo = re.sub(
        r"rgba\(\s*121\s*,\s*81\s*,\s*179\s*,",
        "rgba(61, 93, 145,",
        nuevo
    )

    if original == nuevo:

        print(f"Sin cambios: {archivo.name}")

        continue


    # CREAR COPIA DE SEGURIDAD

    destino = respaldos / archivo.relative_to(raiz)

    destino.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not destino.exists():

        shutil.copy2(archivo, destino)


    # GUARDAR NUEVOS COLORES

    archivo.write_text(
        nuevo,
        encoding="utf-8"
    )

    print(f"Actualizado: {archivo.name}")


print("\nActualizacion de paleta completada.")

print("Copias de seguridad guardadas en:")

print(respaldos)