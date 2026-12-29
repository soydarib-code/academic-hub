from autenticacion import iniciar_sesion

from portal_estudiante import portal_estudiante
from portal_profesor import portal_profesor
from portal_administrador import portal_administrador

from getpass import getpass


def main():

    while True:

        print("\n===== ACADEMIC HUB =====")

        print("1. Iniciar sesion")
        print("0. Salir")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":

            correo = input("Correo: ").strip()
            contrasena = getpass("Contraseña: ")

            usuario = iniciar_sesion(correo, contrasena)

            if usuario is None:

                print("Correo o contraseña incorrectos")
                continue

            print("\nInicio de sesion exitoso")

            if usuario["rol"] == "Estudiante":

                portal_estudiante(usuario)

            elif usuario["rol"] == "Profesor":

                portal_profesor(usuario)

            elif usuario["rol"] == "Administrador":

                portal_administrador(usuario)

            else:

                print("Rol no reconocido")

        elif opcion == "0":

            print("Gracias por utilizar Academic Hub")
            break

        else:

            print("Opcion incorrecta")


if __name__ == "__main__":

    main()