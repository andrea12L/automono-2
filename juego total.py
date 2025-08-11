# -*- coding: utf-8 -*-
"""
Created on Sun Aug 10 21:02:40 2025

@author: PERSONAL
"""

import random

opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"}

while True:           
    print("Elige una opcion: 1=Piedra, 2=Papel, 3=Tijera")
    try:
        usr = int(input("Ingresa un numero: "))
        if usr not in opciones:
            print("Opción inválida. Intenta de nuevo")
            continue
    except ValueError:
        print("Entrada inválida. Intenta de nuevo")
        continue

    pc = random.randint(1,3)
    print(f"Tú: {opciones[usr]}  -  PC: {opciones[pc]}")

    if usr == pc:
        print("Empate")
    elif (usr == 1 and pc == 3) or (usr == 2 and pc == 1) or (usr == 3 and pc == 2):
        print("Ganaste")
    else:
        print("Gana la PC")
#declare la variable otra es para preguntarle al usuario si desea jugar otra vez
    otra = input("¿Deseas jugar otra vez? (si/no): ").lower()
    if otra != 'si':
        break
print("Fin del juego")