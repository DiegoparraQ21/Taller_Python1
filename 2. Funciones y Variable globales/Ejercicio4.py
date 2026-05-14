# Conversor de unidades

import os
os.system('cls')

print("Bienvenido al programa para convertir unidades\n")

def conversor_de_longitud(metros):
    centimetros = metros * 100
    kilometros = metros / 1000
    print(f"La cantidad de metros en centimetros es: {centimetros}")
    print(f"La cantidad de metros en kilometros es: {kilometros}")

def conversor_de_peso(kilos):
    gramos = kilos * 1000
    libras = kilos / 2.2046
    print(f"La cantidad de kilos en gramos es: {gramos}")
    print(f"La cantidad de kilos en libras es: {libras}")

def conversor_de_tiempo(horas):
    minutos = horas * 60
    segundos = horas * 3600
    print(f"La cantidad de horas en minutos es: {minutos}")
    print(f"La cantidad de horas en segundos es: {segundos}")

menu = 0

while menu != 4:
    print("MENU\n")
    print("1. Metros a 'Centimetros y Kilometros'.")
    print("2. Kilos a 'Gramos y Libras'.")
    print("3. Horas a 'Minutos y Segundos'.")
    print("4. Salir")

    menu = int(input("Seleccione una opcion: "))

    if menu == 1:
        metros = int(input("Ingrese los metros que desea convertir: "))
        conversor_de_longitud(metros)
    elif menu == 2:
        kilos = int(input("Ingrese los kilos que desea convertir: "))
        conversor_de_peso(kilos)
    elif menu == 3:
        horas = int(input("Ingrese las horas que desea convertir: "))
        conversor_de_tiempo(horas)
    elif menu == 4:
        print("Programa finalizado")
    else:
        print("Opcion no valida, nuevamente:\n")