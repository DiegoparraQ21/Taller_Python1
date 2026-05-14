# Menu de opciones

import os
os.system('cls')

print("Bienvenido al programa de operaciones arimeticas")

menu = 0

while menu != 4:
    print("1. Sumar dos numeros\n2. Restar dos numeros\n3. Multiplicar dos numeros\n4. Salir ")
    menu = int(input("Ingrese el numero de la operacion que desea realizar (entre 1 y 4): "))

    if (menu < 1) or (menu > 4):
        print("Opcion no valida, solo se aceptan numero del 1 y 4: ")