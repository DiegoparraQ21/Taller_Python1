#  Clasificador de edades

import os
os.system('cls')

print("Bienvenido al programa para clasificar tu edad")

edad = int(input("Escribe tu edad: "))

if (edad >= 0) and (edad <= 12):
    print("Niño")
elif (edad >= 13) and (edad <= 17):
    print("Adolescente")
elif (edad >= 18) and (edad <= 64):
    print("Adulto")
else:
    print("Adulto mayor")