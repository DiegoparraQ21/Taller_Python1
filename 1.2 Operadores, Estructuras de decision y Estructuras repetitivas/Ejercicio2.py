# Calculadora de descuentos

import os
os.system("cls")

print("Bienvenido al programa para calcular el descuento de tu compra")
monto = int(input("Ingrese el valor total a pagar: "))

if monto <= 20000:
    print("Sin descuento")
elif (monto > 20000) and (monto <= 50000):
    descuento = monto * 0.05
    totalPagar = monto - descuento
    print(f"5% descuento: {descuento}, el total a pagar  es: {totalPagar}")
elif (monto > 50000) and (monto <= 100000):
    descuento = monto * 0.10
    totalPagar = monto - descuento
    print(f"10% descuento: {descuento}, el total a pagar  es: {totalPagar}")
else:
    descuento = monto * 0.15
    totalPagar = monto - descuento
    print(f"15% descuento: {descuento}, el total a pagar  es: {totalPagar}")