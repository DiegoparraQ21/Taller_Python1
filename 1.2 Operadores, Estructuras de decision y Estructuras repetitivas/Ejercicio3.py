# Contador de numero pares

import os
os.system('cls')

print("Bienvenido al programa para contar los numeros pares")

numero = int(input("Ingrese un numero mayor a 1: "))

for i in range(1, numero):
    if i % 2 == 0:
        print(i)