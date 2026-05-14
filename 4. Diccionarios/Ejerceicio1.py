# Sistema de gestion estudiantil

import os
os.system('cls')

print("Bienvenido al programa de gestion estudiantil")

estudiantes = []

def registro_estudiante():
    
    while True:
        nombre = input("\nIngrese el nombre del estudiante: ").lower()
        edad = int(input("Ingrese la edad del estudiante: "))
        carrera = input("Ingrese la carrera: ").lower()
        cantidad = int(input("Ingrese la cantidad de materias que desea registrar: "))

        materias = {}

        for i in range(cantidad):
            materia = input(f"Ingrese la materia #{i+1}: ").lower()
            nota = float(input(f"Ingrese la nota de {materia}: "))

            materias[materia] = nota

        estudiante = {
            "nombre": nombre,
            "edad": edad,
            "carrera": carrera,
            "materias": materias
        }

        estudiantes.append(estudiante)

        continuar = input("¿Desea registrar otro estudiante? (si/no): ").lower()

        if continuar != "si":
            break

def calificaciones_materia():
    for estudiante in estudiantes:
        print(f"Estudiante: {estudiante['nombre']}")
        for materia, nota in estudiante['materias'].items():
            print(f"{materia}: {nota}")

def calculo_promedio_general():
    for estudiante in estudiantes:
        notas = estudiante["materias"].values()
        promedio = sum(notas) / len(notas)
        print(f"{estudiante['nombre']} -> Promedio: {promedio:.2f}")

def busqueda_por_carrera():
    buscar = input("Ingrese la carrera que desea buscar: ").lower()
    encontrados = False

    for estudiante in estudiantes:

        if estudiante["carrera"] == buscar:

            print(f"\nNombre: {estudiante['nombre']}")
            print(f"Edad: {estudiante['edad']}")
            print(f"Carrera: {estudiante['carrera']}")

            encontrados = True

    if not encontrados:
        print("No se encontraron estudiantes")

def reporte_general():
    print("\n----REPORTE GENERAL----")

    for estudiante in estudiantes:

        print(f"\nNombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Carrera: {estudiante['carrera']}")

        print("Materias: ")

        for materia, nota in estudiante["materias"].items():
            print(f"{materia}: {nota}")

        promedio = sum(estudiante["materias"].values()) / len(estudiante["materias"])
        print(f"Promedio general: {promedio:.2f}")

while True:
    print("\n--MENU--")
    print("1. Registrar estudiante")
    print("2. Calificaciones por materia")
    print("3. Promedio general")
    print("4. Buscar por carrera")
    print("5. Generar reporte")
    print("6. Salir")

    opcion = input("Seleccione una opcion: ")
    
    if opcion == "1":
        registro_estudiante()
    elif opcion == "2":
        calificaciones_materia()
    elif opcion == "3":
        calculo_promedio_general()
    elif opcion == "4":
        busqueda_por_carrera()
    elif opcion == "5":
        reporte_general()
    elif opcion == "6":
        print("Programa finalizado")
        break
    else:
        print("Opcion invalida")