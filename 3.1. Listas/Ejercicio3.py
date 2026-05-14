# Juegos de adivinanza de listas

import os
import random
os.system('cls')

print("Bienvenido al programa de adivinanza de listas numericas\n")

lista_secreta = [random.randint(1, 10) for _ in range (5)]
cant_intentos = 0

while True:
    jugador = list(map(int, input("Ingresa 5 numeros del 1 al 10 separados por espacio: ").split()))

    if len(jugador) != 5:
        print("Debes ingresar exactamente 5 numeros")
        continue

    cant_intentos += 1

    posiciones_correctas = 0

    for i in range (5):
        if jugador[i] == lista_secreta[i]:
            posiciones_correctas += 1

    if jugador == lista_secreta:
        print("Adivinanza correcta")
        print(f"El numero de intentos fueron: {cant_intentos}")
        break
    else:
        print(f"Tienes {posiciones_correctas} numeros en las posiciones correctas")