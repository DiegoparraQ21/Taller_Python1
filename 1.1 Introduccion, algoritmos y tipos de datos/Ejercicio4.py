# Manipulacion de texto

import os
os.system('cls')

print("Bienvenido al programa para manipular una frase")

frase = str(input("Ingrese una frase: "))

print(f"Minuscula: ", frase.lower())
print(f"Mayuscula: ", frase.upper())
palabras = frase.split()
print(f"Cantidad de palabras: ", len(palabras))
print(f"La primera palabra es: ", palabras[0])
print(f"La ultima palabra es: ", palabras[-1])
