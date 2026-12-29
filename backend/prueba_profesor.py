from profesores import consultar_profesor
from profesores import consultar_asignaciones
from profesores import consultar_alumnos
from profesores import evaluaciones_profesor
from profesores import calificaciones_profesor
from profesores import cargar_nota
from profesores import modificar_nota
from profesores import publicar_trabajo

from datetime import date
from decimal import Decimal, InvalidOperation


id_profesor = int(input("Ingrese el ID del profesor: "))

profesor = consultar_profesor(id_profesor)

if profesor is None:

    print("El profesor no existe")

else:

    print("\nBienvenido/a",
          profesor["nombre"],
          profesor["apellido"])

    anio = int(input("Ingrese el ciclo lectivo: "))

    opcion = ""

    while opcion != "0":

        print("\n===== PORTAL DEL PROFESOR =====")

        print("1. Datos personales")
        print("2. Cursos y materias asignadas")
        print("3. Consultar estudiantes")
        print("4. Consultar evaluaciones")
        print("5. Consultar calificaciones")
        print("6. Cargar calificacion")
        print("7. Modificar calificacion")
        print("8. Publicar trabajo practico")
        print("0. Salir")

        opcion = input("\nSeleccione una opcion: ")

        try:

            if opcion == "1":

                print(profesor)

            elif opcion == "2":

                for asignacion in consultar_asignaciones(
                        id_profesor, anio):

                    print(asignacion)

            elif opcion == "3":

                id_asignacion = int(input("ID asignacion: "))

                for alumno in consultar_alumnos(
                        id_profesor, id_asignacion):

                    print(alumno)

            elif opcion == "4":

                id_asignacion = int(input("ID asignacion: "))

                for evaluacion in evaluaciones_profesor(
                        id_profesor, id_asignacion):

                    print(evaluacion)

            elif opcion == "5":

                id_asignacion = int(input("ID asignacion: "))

                for nota in calificaciones_profesor(
                        id_profesor, id_asignacion):

                    print(nota)

            elif opcion == "6":

                id_inscripcion = int(input("ID inscripcion: "))
                id_evaluacion = int(input("ID evaluacion: "))
                nota = Decimal(input("Nota: "))
                observaciones = input("Observaciones: ")

                resultado = cargar_nota(
                    id_profesor,
                    id_inscripcion,
                    id_evaluacion,
                    nota,
                    observaciones
                )

                print(resultado)

            elif opcion == "7":

                id_calificacion = int(input("ID calificacion: "))
                nueva_nota = Decimal(input("Nueva nota: "))

                print(modificar_nota(
                    id_profesor,
                    id_calificacion,
                    nueva_nota
                ))

            elif opcion == "8":

                id_asignacion = int(input("ID asignacion: "))
                titulo = input("Titulo: ")
                descripcion = input("Descripcion: ")

                fecha_entrega = date.fromisoformat(
                    input("Fecha entrega (AAAA-MM-DD): ")
                )

                print(publicar_trabajo(
                    id_profesor,
                    id_asignacion,
                    titulo,
                    descripcion,
                    fecha_entrega
                ))

            elif opcion == "0":

                print("Hasta luego")

            else:

                print("Opcion incorrecta")

        except (ValueError, InvalidOperation):

            print("Los datos ingresados no son validos")