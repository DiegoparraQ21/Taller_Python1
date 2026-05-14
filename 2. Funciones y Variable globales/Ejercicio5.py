# Sistema de inventario simple

import os
os.system('cls')

print("Bienvenido al programa para controlar el inventario\n")

productos_disponibles = 100
reduccion = 0
aumento = 0

def vender_producto(cantidad):
    global productos_disponibles
    if cantidad <= productos_disponibles:
        productos_disponibles -= cantidad
        print(f"Se vendieron {cantidad} productos")
    else:
        print("No hay suficientes productos en inventario")

def reabastecer(cantidad):
    global productos_disponibles
    productos_disponibles += cantidad
    print(f"Se agregaron {cantidad} productos")

def consultar_inventario():
    return productos_disponibles

def inventario_bajo():
    return productos_disponibles < 10
    
def reporte_inventario():
    print("==REPORTE DE INVENTARIO==")
    print(f"Productos disponibles: {productos_disponibles}")
    if inventario_bajo():
        print("ALERTA: Inventario bajo")
    else:
        print("Inventario en nivel normal")

menu = 0

while menu != 5:
    print("MENU\n")
    print("1. Vender")
    print("2. Reabastecer")
    print("3. Consultar inventario")
    print("4. Reporte de inventario")
    print("5. Salir")

    menu = int(input("Seleccione una opcion: "))

    if menu == 1:
        productos = int(input("Ingrese la cantidad de productos a vender: "))
        vender_producto(productos)

    elif menu == 2:
        productos = int(input("Ingrese la cantidad de productos a agregar: "))
        reabastecer(productos)

    elif menu == 3:
        print(f"El inventario es: {consultar_inventario()} productos")
    
    elif menu == 4:
        reporte_inventario()

    elif menu == 5:
        print("Programa finalizado")

    else:
        print("Opcion no valida")