# Tienda virtual basica

import os
os.system('cls')

print("Bienvenido al programa para calcular el precio de tus productos")

producto = str(input("Ingrese el nombre del producto: "))
precio = float(input("Ingrese el precio del producto: "))
cantidad = float(input("Ingrese la cantidad a comprar: "))

subTotal = precio * cantidad
IVA = subTotal * 0.19
total_pagar = subTotal + IVA

print(f"El total a pagar de es: {total_pagar} ")