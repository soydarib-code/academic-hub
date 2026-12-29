from autenticacion import crear_usuario


# Funcion para solicitar la contraseña
def solicitar_contrasena():

    while True:

        contrasena = input("Ingrese una contraseña: ")

        if len(contrasena) >= 8:
            return contrasena

        print("La contraseña debe tener al menos 8 caracteres")


# Menu principal
print("===== CREAR USUARIOS =====")

print("1. Crear estudiante")
print("2. Crear profesor")
print("3. Crear administrador")
print("0. Salir")

opcion = input("Seleccione una opcion: ")


# Crear estudiante
if opcion == "1":

    correo = input("Correo del estudiante: ")
    id_estudiante = int(input("ID del estudiante: "))
    contrasena = solicitar_contrasena()

    print(crear_usuario(
        correo,
        contrasena,
        "Estudiante",
        id_estudiante=id_estudiante
    ))


# Crear profesor
elif opcion == "2":

    correo = input("Correo del profesor: ")
    id_profesor = int(input("ID del profesor: "))
    contrasena = solicitar_contrasena()

    print(crear_usuario(
        correo,
        contrasena,
        "Profesor",
        id_profesor=id_profesor
    ))


# Crear administrador
elif opcion == "3":

    correo = input("Correo del administrador: ")
    contrasena = solicitar_contrasena()

    print(crear_usuario(
        correo,
        contrasena,
        "Administrador"
    ))


elif opcion == "0":

    print("Hasta luego")


else:

    print("Opcion incorrecta")
    