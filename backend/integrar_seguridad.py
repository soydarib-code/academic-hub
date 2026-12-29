from pathlib import Path
import shutil


raiz = Path(__file__).resolve().parent.parent

archivo = raiz / "backend" / "app.py"

respaldos = raiz / "respaldos_seguridad"

codigo = archivo.read_text(encoding="utf-8")

original = codigo


# ==========================================
# COMPROBAR ARCHIVOS NECESARIOS
# ==========================================

archivos_necesarios = [

    raiz / "backend" / "seguridad.py",

    raiz / "frontend" / "templates"
    / "errores" / "error.html",

    raiz / "frontend" / "static"
    / "css" / "errores.css"

]

for necesario in archivos_necesarios:

    if not necesario.is_file():

        raise RuntimeError(
            f"Falta crear: {necesario}"
        )

    if not necesario.read_text(
        encoding="utf-8"
    ).strip():

        raise RuntimeError(
            f"Archivo vacio: {necesario}"
        )


# ==========================================
# IMPORTAR MODULO DE SEGURIDAD
# ==========================================

importacion = (

    "from seguridad import "
    "registrar_seguridad, registrar_sesion"

)

if importacion not in codigo:

    marca = "from conexion import conectar"

    if marca not in codigo:

        raise RuntimeError(
            "No se encontro la importacion de conexion"
        )

    codigo = codigo.replace(

        marca,

        marca + "\n" + importacion,

        1

    )


# ==========================================
# REGISTRAR SESION AL INICIAR LOGIN
# ==========================================

if "registrar_sesion(app," not in codigo:

    marca = (
        '            session["id_usuario"] = '
        'usuario["id_usuario"]'
    )

    if marca not in codigo:

        raise RuntimeError(
            "No se encontro el inicio de sesion esperado"
        )

    nuevo = (
        '            if not registrar_sesion(app, '
        'usuario["id_usuario"], contrasena):\n'
        '                session.clear()\n'
        '                return redirect(url_for("login"))\n\n'
        + marca
    )

    codigo = codigo.replace(
        marca,
        nuevo,
        1
    )


# ==========================================
# REGISTRAR SEGURIDAD EN FLASK
# ==========================================

if "registrar_seguridad(app)" not in codigo:

    marca = 'if __name__ == "__main__":'

    if marca not in codigo:

        raise RuntimeError(
            "No se encontro el inicio de Flask"
        )

    codigo = codigo.replace(

        marca,

        "registrar_seguridad(app)\n\n\n"

        + marca,

        1

    )


# ==========================================
# DESACTIVAR DEBUG
# ==========================================

codigo = codigo.replace(

    "app.run(debug=True)",

    "app.run(debug=False)"

)


# ==========================================
# VALIDAR SINTAXIS
# ==========================================

compile(
    codigo,
    str(archivo),
    "exec"
)


# ==========================================
# CREAR RESPALDO
# ==========================================

if original != codigo:

    destino = respaldos / "backend" / "app.py"

    destino.parent.mkdir(

        parents=True,

        exist_ok=True

    )

    if not destino.exists():

        shutil.copy2(
            archivo,
            destino
        )

    archivo.write_text(

        codigo,

        encoding="utf-8"

    )

    print("app.py actualizado correctamente.")

else:

    print("La seguridad ya estaba integrada.")


print("\nIntegracion de seguridad completada.")

print("Respaldos:")
print(respaldos)