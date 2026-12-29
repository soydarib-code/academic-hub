from estudiantes import consultar_estudiante
from estudiantes import consultar_notas
from estudiantes import consultar_promedios
from estudiantes import consultar_horarios
from estudiantes import consultar_asistencias
from estudiantes import resumen_asistencias
from estudiantes import consultar_trabajos
from estudiantes import consultar_evaluaciones


def portal_estudiante(usuario):

    if usuario["rol"] != "Estudiante":
        print("Acceso denegado")
        return

    id_estudiante = usuario["id_estudiante"]

    estudiante = consultar_estudiante(id_estudiante)

    if estudiante is None:
        print("El estudiante no existe")
        return

    print("\nBienvenido/a",
          estudiante["nombre"],
          estudiante["apellido"])

    try:
        anio = int(input("Ingrese el ciclo lectivo: "))
    except ValueError:
        print("Año incorrecto")
        return

    opcion = ""

    while opcion != "0":

        print("\n===== PORTAL DEL ESTUDIANTE =====")

        print("1. Datos personales")
        print("2. Calificaciones")
        print("3. Promedios")
        print("4. Horarios")
        print("5. Asistencias")
        print("6. Resumen de asistencias")
        print("7. Trabajos practicos")
        print("8. Evaluaciones")
        print("9. Cambiar ciclo lectivo")
        print("0. Cerrar sesion")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":

            print(estudiante)

        elif opcion == "2":

            for nota in consultar_notas(id_estudiante):
                print(nota)

        elif opcion == "3":

            for promedio in consultar_promedios(id_estudiante):
                print(promedio)

        elif opcion == "4":

            for horario in consultar_horarios(id_estudiante, anio):
                print(horario)

        elif opcion == "5":

            for asistencia in consultar_asistencias(id_estudiante, anio):
                print(asistencia)

        elif opcion == "6":

            for estado in resumen_asistencias(id_estudiante, anio):
                print(estado)

        elif opcion == "7":

            for trabajo in consultar_trabajos(id_estudiante, anio):
                print(trabajo)

        elif opcion == "8":

            for evaluacion in consultar_evaluaciones(id_estudiante, anio):
                print(evaluacion)

        elif opcion == "9":

            try:
                anio = int(input("Nuevo ciclo lectivo: "))
            except ValueError:
                print("Año incorrecto")

        elif opcion == "0":

            print("Sesion cerrada")

        else:

            print("Opcion incorrecta")