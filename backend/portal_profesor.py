from profesores import consultar_profesor
from profesores import consultar_asignaciones
from profesores import consultar_alumnos
from profesores import evaluaciones_profesor
from profesores import calificaciones_profesor
from profesores import cargar_nota
from profesores import modificar_nota
from profesores import publicar_trabajo
from profesores import crear_evaluacion
from profesores import consultar_periodos
from profesores import consultar_tipos_evaluacion

from datetime import date
from decimal import Decimal, InvalidOperation


def portal_profesor(usuario):

    if usuario["rol"] != "Profesor":
        print("Acceso denegado")
        return

    id_profesor = usuario["id_profesor"]

    profesor = consultar_profesor(id_profesor)

    if profesor is None:
        print("El profesor no existe")
        return

    print("\nBienvenido/a",
          profesor["nombre"],
          profesor["apellido"])

    try:
        anio = int(input("Ingrese el ciclo lectivo: "))
    except ValueError:
        print("Año incorrecto")
        return

    opcion = ""

    while opcion != "0":

        print("\n===== PORTAL DEL PROFESOR =====")

        print("1. Datos personales")
        print("2. Cursos y materias")
        print("3. Consultar estudiantes")
        print("4. Consultar evaluaciones")
        print("5. Consultar calificaciones")
        print("6. Cargar calificacion")
        print("7. Modificar calificacion")
        print("8. Publicar trabajo practico")
        print("9. Crear evaluacion")
        print("10. Cambiar ciclo lectivo")
        print("0. Cerrar sesion")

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

                if not nota.is_finite():
                    print("Nota incorrecta")
                    continue

                print(cargar_nota(
                    id_profesor,
                    id_inscripcion,
                    id_evaluacion,
                    nota,
                    observaciones
                ))

            elif opcion == "7":

                id_calificacion = int(input("ID calificacion: "))
                nueva_nota = Decimal(input("Nueva nota: "))

                if not nueva_nota.is_finite():
                    print("Nota incorrecta")
                    continue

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

            elif opcion == "9":

                print("\nASIGNACIONES")

                for asignacion in consultar_asignaciones(
                        id_profesor, anio):

                    print(asignacion)

                id_asignacion = int(input("ID asignacion: "))

                print("\nPERIODOS")

                for periodo in consultar_periodos(anio):
                    print(periodo)

                id_periodo = int(input("ID periodo: "))

                print("\nTIPOS DE EVALUACION")

                for tipo in consultar_tipos_evaluacion():
                    print(tipo)

                id_tipo = int(input("ID tipo: "))

                titulo = input("Titulo: ")
                descripcion = input("Descripcion: ")

                fecha = date.fromisoformat(
                    input("Fecha (AAAA-MM-DD): ")
                )

                print(crear_evaluacion(
                    id_profesor,
                    id_asignacion,
                    id_periodo,
                    id_tipo,
                    titulo,
                    descripcion,
                    fecha
                ))

            elif opcion == "10":

                anio = int(input("Nuevo ciclo lectivo: "))

            elif opcion == "0":

                print("Sesion cerrada")

            else:

                print("Opcion incorrecta")

        except (ValueError, InvalidOperation):

            print("Los datos ingresados no son validos")