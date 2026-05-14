# Tienda Virtual

import os
os.system('cls')

print("Bienvenido al programa de e-comerce")
print("Si compras mas de (2) productos obtendras el (20%) de descuento")

catalogo = [
    {"nombre": "Nevera", "precio": 2000, "categoria": "Electrodomesticos", "stock": 4},
    {"nombre": "Celular", "precio": 1100, "categoria": "Tecnologia", "stock": 7},
    {"nombre": "Sofa", "precio": 1500, "categoria": "Muebles", "stock": 3},
    {"nombre": "Aspiradora", "precio": 300, "categoria": "Aseo", "stock": 5}
]

carrito = []

def catalogo_de_productos():
    print("\n----CATALOGO DE PRODUCTOS----")
    for i, producto in enumerate(catalogo):
        print(f"{i+1}. {producto['nombre']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Categoria: {producto['categoria']}")
        print(f"Stock: {producto['stock']}")

def carrito_de_compras():

    catalogo_de_productos()

    opcion = int(input("Seleccione el numero del producto: ")) - 1

    if opcion >= 0 and opcion < len(catalogo):

        producto = catalogo[opcion]

        if producto["stock"] > 0:

            carrito.append(producto)

            producto["stock"] -= 1

            print(f"{producto['nombre']} agregado al carrito")

        else:
            print("No hay stock disponible")

def total_pagar_descuento():
    if len(carrito) == 0:
        print("El carrito esta vacio")
        return
    
    total = 0

    print("\n----CARRITO DE COMPRAS----")

    for producto in carrito:
        print(f"{producto['nombre']} - ${producto['precio']}")
        total += producto["precio"]

    print(f"\nSubtotal: ${total}")

    if len(carrito) > 2:
        descuento = total * 0.20
        total -= descuento
        print(f"Descuento aplicado: ${descuento}")

    print(f"Total a pagar: ${total}")

def inventario():
    print("\n----Inventario----")

    for producto in catalogo:
        print(f"{producto['nombre']} -> Stock: {producto['stock']}")

while True:
    print("\n--MENU--")
    print("1. Ver catalogo")
    print("2. Agregar producto al carrito")
    print("3. Total a pagar con descuento")
    print("4. Gestion de inventario")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")
    
    if opcion == "1":
        catalogo_de_productos()
    elif opcion == "2":
        carrito_de_compras()
    elif opcion == "3":
        total_pagar_descuento()
    elif opcion == "4":
        inventario()
    elif opcion == "5":
        print("Programa finalizado")
        break
    else:
        print("Opcion invalida")
