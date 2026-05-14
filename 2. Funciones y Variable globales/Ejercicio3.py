# Juego de adivinanza mejorado

import os
os.system('cls')

print("Bienvenido al programa de adivinanza numerica\n")

contador_intentos = 0
numeros_ingresados = []

def numero_aleatorio():
    return 50

def adivinanza_correcta(adivinanza, numero):
    if adivinanza == numero:
        print("¡ADIVINANZA CORRECTA!")
        return True
    elif adivinanza < numero:
        print("El numero es menor al correcto")
    else:
        print("El numero es mayor al correcto")
    return False

def cantidad_de_intentos():
    global contador_intentos
    contador_intentos += 1

def estadisticas_finales():
    print(f"Los numeros ingresados han sido: {numeros_ingresados}")
    print(f"La cantidad de intentos fueron: {contador_intentos}")

numero = numero_aleatorio()

while True:
    adivinanza = int(input("Ingrese un numero aleatorio del 1 al 100: "))

    numeros_ingresados.append(adivinanza)

    cantidad_de_intentos()

    if adivinanza_correcta(adivinanza, numero):
        break

estadisticas_finales()