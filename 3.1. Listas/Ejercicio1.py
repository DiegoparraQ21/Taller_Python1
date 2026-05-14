# Sistema de inventario de tienda

import os
os.system('cls')

print("Bienvenido al programa para controlar el inventario\n")

productos = {}

def agregar_productos():
    nombre = input("Agregue el nombre del producto: ")
    cantidad = int(input("Agregue la cantidad: "))
    productos[nombre] = cantidad
    print("Producto agregado correctamente\n")

def buscar_productos():
    nombre = input("Ingrese el producto que desea buscar: ")

    if nombre in productos:
        print(f"{nombre}: {productos[nombre]} unidades\n")
    else:
        print("No se encontro el producto\n")

def actualizar_cantidades():
    nombre = input("Ingrese el producto a actualizar: ")

    if nombre in productos:
        producto_actualizado = int(input("Ingrese la nueva cantidad: "))
        productos[nombre] = producto_actualizado
        print("Cantidad actualizada\n")
    else:
        print("No se encontro el producto\n")

def inventario_completo():
    print("\nInventario completo")

    if len(productos) == 0:
        print("No hay productos registrados\n")
    else:
        for nombre, cantidad in productos.items():
            print(f"{nombre}: {cantidad} unidades")
        print()

def stock_bajo():
    print("\nProductos con stock bajo (< 5) ")
    encontrado= False

    for nombre, cantidad in productos.items():
        if cantidad < 5:
            print(f"{nombre}: {cantidad} unidades")
            encontrado = True
    if not encontrado:
        print("No hay productos con stock bajo")

    print()

menu = 0

while menu != 6:
    print("MENU\n")
    print("1. Agregar productos")
    print("2. Buscar producto")
    print("3. Actualizar cantidades")
    print("4. Inventario completo")
    print("5. Mostrar stock bajo")
    print("6. Salir")

    menu = int(input("Seleccione una opcion: "))

    if menu == 1:
        agregar_productos()
    elif menu == 2:
        buscar_productos()
    elif menu == 3:
        actualizar_cantidades()
    elif menu == 4:
        inventario_completo()
    elif menu == 5:
        stock_bajo()
    elif menu == 6:
        print("Saliendo del programa")
    else:
        print("Opcion invalida\n")
