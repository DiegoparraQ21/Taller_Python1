# Simulador de playlist musical

import os
import random
os.system('cls')

print("Bienvenido al programa para que simula una playlist musical")

playlist = []
indice_actual = 0

def agregar_canciones():
    titulo = input("Ingrese el nombre de la cancion: ")
    artista = input("ingrese el nombre del artista: ")
    duracion = float(input("Ingrese la duracion de  la cancion (minutos): "))

    cancion = {
        "Titulo": titulo,
        "Artista": artista,
        "Duracion": duracion
    }

    playlist.append(cancion)

    print("Cancion agregada correctamente")

def reproducir_canciones():
    global indice_actual

    if len(playlist) == 0:
        print("Playlist vacia")
        return
    
    while True:
    
        print("\nReproduciendo: ")
        print(f"{playlist[indice_actual]['Titulo']} - {playlist[indice_actual]['Artista']}")

        print("\n1. Siguiente")
        print("2. Anterior")
        print("3. Salir al menu principal")

        opcion = input("Seleccione una opcion: ")

        
        if opcion == "1":
            indice_actual = (indice_actual + 1) % len(playlist)
        elif opcion == "2":
            indice_actual = (indice_actual - 1) % len(playlist)
        elif opcion == "3":
            print("Saliendo al menu principal...")
            break
        else:
            print("Opcion invalida")
            
def modo_aleatorio():
    if len(playlist) == 0:
        print("Playlist vacia")
        return
    
    cancion = random.choice(playlist)

    print("\nModo aleatorio")
    print(f"{cancion['Titulo']} - {cancion['Artista']}")

def buscador_canciones():
    buscar = input("Ingrese el nombre de la cancion a buscar: ")
    
    encontrada = False

    for cancion in playlist:
        if buscar in cancion["Titulo"].lower():
            print("\nCancion encontrada")
            print(f"{cancion['Titulo']} - {cancion['Artista']}")
            encontrada = True
        
    if not encontrada:
            print("Cancion no encontrada")

def duracion_playlist():
    total = 0

    for cancion in playlist:
        total += cancion['Duracion']

    print(f"Duracion total: {total} minutos")

while True:
    print("\n====MENU====")
    print("1. Agregar cancion")
    print("2. Reproducir")
    print("3. Activar modo aleatorio")
    print("4. Buscar cancion")
    print("5. Duracion total de la playlist")
    print("6. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        agregar_canciones()
    elif opcion == "2":
        reproducir_canciones()
    elif opcion == "3":
        modo_aleatorio()
    elif opcion == "4":
        buscador_canciones()
    elif opcion == "5":
        duracion_playlist()
    elif opcion == "6":
        print("Saliendo del programa")
        break
    else:
        print("Opcion no valida")