# Organizador de estudiantes y calificaciones

import os
os.system('cls')

print("Bienvenido al programa para calcular el promedio estudiantil")

lista_estudiantes = {}
 
def agregar_estudiantes():

    nombre = input("Ingrese el nombre del estudiante: ")
    Cant_notas = int(input("Ingrese la cantidad de notas: "))
    calificaciones = []

    for i in range(Cant_notas):
        nota = float(input(f"Ingrese la nota {i+1}: "))
        calificaciones.append(nota)
    
    lista_estudiantes[nombre] = calificaciones

def eliminar_estudiantes():
    nombre = input("Ingrese el nombre del estudiante que quiere eliminar: ")
   
    if nombre in lista_estudiantes:
       lista_estudiantes.pop(nombre)
       print("Estudiante eliminado")
    else:
      print("El estudiante no existe")
       

def promedio_estudiante(nombre):
    if nombre in lista_estudiantes:
        notas = lista_estudiantes[nombre]
        promedio = sum(notas) / len(notas)
        return promedio
    return 0
    
def promedio_grupo():

    total = 0
    cantidad = 0

    for notas in lista_estudiantes.values():
        total += sum(notas)
        cantidad += len(notas)
    if cantidad == 0:
        return 0
    
    return total / cantidad

def mejor_peor_estudiante():
    if len(lista_estudiantes) == 0:
        return None
    mejor = max(lista_estudiantes, key=lambda x: promedio_estudiante(x))
    peor = min(lista_estudiantes, key=lambda x: promedio_estudiante(x))

    return mejor, peor

def reporte_completo():
    print("Reporte completo\n")

    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados")
        return

    for nombre, notas in lista_estudiantes.items():
        promedio = promedio_estudiante(nombre)

        print(f"Estudiante: {nombre}")
        print(f"Calificaciones: {notas}")
        print(f"Promedio: {promedio:.2f}")

    print(f"Promedio general del grupo: {promedio_grupo():.2f}")

    mejor, peor = mejor_peor_estudiante()

    print(f"Mejor estudiante: {mejor}")
    print(f"Peor estudiante: {peor}")

while True:
    print("\n--MENU--")
    print("1. Agregar estudiante")
    print("2. Eliminar estudiante")
    print("3. Generar reporte")
    print("4. Salir")

    opcion = input("Seleccione una opcion: ")
    
    if opcion == "1":
        agregar_estudiantes()
    elif opcion == "2":
        eliminar_estudiantes()
    elif opcion == "3":
        reporte_completo()
    elif opcion == "4":
        print("Programa finalizado")
        break
    else:
        print("Opcion invalida")