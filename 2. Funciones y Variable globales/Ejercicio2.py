# Sistema de notas estudiantil

import os
os.system('cls')

print("Bienvenido al programa para calcular las notas estudiantiles de 0 a 5.0\n")

notas_ = []

def agregar_nota(nota):
    notas_.append(nota)

def calcular_promedio():
    if len(notas_) == 0:
        return 0
    promedio = sum(notas_) / len(notas_)
    return promedio

def contar_notas():
    return len(notas_)

def reset_notas():
    notas_.clear()
    print("Todas las notas han sido eliminadas")

def mostrar_estado():
    print("Resumen actual\n")
    print("Notas ingresadas: ", notas_)
    print("Cantidad de notas: ", contar_notas())
    print("El promedio actual es: ", round(calcular_promedio(), 2))

    if contar_notas() == 0:
        print("Sin notas")
    elif calcular_promedio() >= 3.0:
        print("Estado: Aprobado")
    else:
        print("Estado: Reprobado")

menu = 0

while menu != 5:
    print("MENU\n")
    print("1. Ingresar nota")
    print("2. Calcular promedio")
    print("3. Mostrar estado")
    print("4. Eliminar datos")
    print("5. Salir")

    menu = int(input("Seleccione una opcion: "))

    if menu == 1:
        nota = float(input("Ingrese la nota: "))
        agregar_nota(nota)

    elif menu == 2:
        print("Promedio: ", calcular_promedio())

    elif menu == 3:
        mostrar_estado()

    elif menu == 4:
        reset_notas()

    elif menu == 5:
        print("Programa finalizado")

    else:
        print("Opcion invalida, nuevamente: ")
