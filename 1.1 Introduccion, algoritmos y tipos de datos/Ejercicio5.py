# Calculadora de propina

import os
os.system('cls')

print("Bienvenido al programa para calcular la propina")

montoTotal = float(input("Ingrese el monto total de la cuenta: "))
propina = int(input("Ingrese el porcentsaje de propina deseado (10%, 15%, 20%)"))

match propina: 
    case 10:
        porcentaje = 0.10
    case 15:
        porcentaje = 0.15
    case 20:
        porcentaje = 0.20
    case _:
        print("Porcentaje no valido")
        exit()

montoPropina = montoTotal * porcentaje
totalPagar = montoTotal + montoPropina

print("DESGLOSE COMPLETO: ")
print(f"Monto total de la cuenta: ${montoTotal}")
print(f"Porcentaje de propina: {propina}%")
print(f"Monto total de propina: ${montoPropina}")
print(f"Total a pagar con propina incluida: ${totalPagar}")