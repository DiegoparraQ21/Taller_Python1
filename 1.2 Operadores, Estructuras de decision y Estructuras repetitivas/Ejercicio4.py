# Validador de contraseña

import os
os.system('cls')

print("Bienvenido al programa para validar tu  contraseña")

claveCorrecta = "python123"
contraseña = ""
cantIntentos = 0

while contraseña != claveCorrecta:
    contraseña = input("Ingrese la contraseña: ")
    cantIntentos += 1

    if contraseña == claveCorrecta:
            print("Acceso concedido")
            print(f"Intentos: {cantIntentos}")
    else:
          print("Contraseña incorrecta, vuelve a intentarlo: ")