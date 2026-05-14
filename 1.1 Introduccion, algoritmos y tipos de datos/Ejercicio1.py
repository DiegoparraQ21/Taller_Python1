# calculadora IMC 

import os
os.system('cls')

print("Bienvenido al programa para calcular tu IMC")

peso = float(input("Ingrese el peso en Kilogramos: "))
altura = float(input("Ingrese la altura en metros: "))
IMC = peso / (altura**2)

if IMC < 18.5: 
    print("Bajo peso")
elif (IMC >= 18.5) and (IMC < 25): 
    print("Peso normal")
elif (IMC >= 25) and (IMC < 30): 
    print("Sobrepeso")
else:
    print("Obesidad")

print(f"Su indice de masa corporal IMC es {IMC:.2f} ")
