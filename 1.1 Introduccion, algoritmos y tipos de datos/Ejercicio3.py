# Coversor de tiempo

import os
os.system('cls')

print("Bienvenido al programa para convertir los minutos a horas")

minutos = int(input("Ingrese los minutos a covertir en horas: "))
horas = minutos //60
minutos_restantes = minutos%60

print(f'{minutos} minutos equivalen a {horas} horas y {minutos_restantes} minutos')