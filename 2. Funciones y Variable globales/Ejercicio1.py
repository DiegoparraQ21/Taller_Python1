# Calculadora de areas

import os
os.system('cls')

print("Bienvenido al programa para calcular el area de las figuras geometricas")

def cuadrado_area(lado):
    return  lado**2

def rectangulo_area(base, altura):
    return base*altura

def triangulo_area(base, altura):
    return (base * altura) / 2

def circulo_area(radio):
    pi = 3.14159
    return pi * radio**2

menu = 0

while menu != 5:
    print("1. Area cuadrado\n2. Area rectangulo\n3. Area triangulo\n4. Area circulo\n5. Salir ")
    menu = int(input("Ingrese la opcion de la figura geometrica que desea calcular el area: "))

    if menu == 1:
        lado = float(input("Ingrese el lado del cuadrado: "))
        print("El area del cuadrado es: ", cuadrado_area(lado))
    elif menu == 2:
        base = float(input("Ingrese la base del rectangulo: "))
        altura = float(input("Ingrese la altura del rectangulo: "))
        print("El area del rectangulo es: ", rectangulo_area(base, altura))
    elif menu == 3:
        base = float(input("Ingrese la base del triangulo: "))
        altura = float(input("Ingrese la altura del triangulo: "))
        print("El area del triangulo es: ", triangulo_area(base, altura))
    elif menu == 4:
        radio = float(input("Ingrese el radio del circulo: "))
        print("El area del circulo es: ", circulo_area(radio))
    elif menu == 5:
        print("Saliendo del programa")
    else:
        print("Opcion no valida, nuevamente: ")