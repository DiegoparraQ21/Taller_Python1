# Calculadora de estadisticas avanzadas

import os
from collections import Counter
import statistics
os.system('cls')

print("Bienvenido al programa de calculadora avanzada\n")

lista_numeros = []

cantidad = int(input ("Ingresa la cantidad de numeros que deseas calcular: "))

for i in range(cantidad):
    numero = float(input(f"Ingrese el numero {i+1}: "))
    lista_numeros.append(numero)

if len(lista_numeros) == 0:
    print("No se ingreso ningun numero")
else:
    promedio = sum(lista_numeros) / len(lista_numeros)

    mediana = statistics.median(lista_numeros)

    try:
        moda = statistics.mode(lista_numeros)
    except:
        moda = "No hay una moda unica"

    mayores = [num for num in lista_numeros if num > promedio]
    menores = [num for num in lista_numeros if num < promedio]

    rango = max(lista_numeros) - min(lista_numeros)

    frecuencia = Counter(lista_numeros)

    print("\nResultados")
    print(f"Promedio: {promedio}")
    print(f"Mediana: {mediana}")
    print(f"Moda: {moda}")

    print(f"\nNumeros mayores al promedio: {mayores}")
    print(f"Numeros menores al promedio: {menores}")

    print(f"\nEl rango es: {rango}")

    print(f"\nFrecuencia de cada numero: {frecuencia}")
    for numero, veces in frecuencia.items():
        print(f"{numero}: {veces} veces")
