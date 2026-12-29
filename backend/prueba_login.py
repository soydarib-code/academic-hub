from autenticacion import iniciar_sesion
from getpass import getpass


print("===== ACADEMIC HUB =====")
print("INICIO DE SESION")

correo = input("Ingrese su correo: ")
contrasena = getpass("Ingrese su contraseña: ")

usuario = iniciar_sesion(correo, contrasena)

if usuario is None:

    print("Correo o contraseña incorrectos")

else:

    print("\nInicio de sesion exitoso")
    print("Correo:", usuario["correo"])
    print("Rol:", usuario["rol"])

    if usuario["rol"] == "Estudiante":

        print("Bienvenido al portal del estudiante")
        print("ID:", usuario["id_estudiante"])

    elif usuario["rol"] == "Profesor":

        print("Bienvenido al portal del profesor")
        print("ID:", usuario["id_profesor"])

    elif usuario["rol"] == "Administrador":

        print("Bienvenido al portal del administrador")