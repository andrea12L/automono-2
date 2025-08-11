# -*- coding: utf-8 -*-
"""
Created on Sun Aug 10 18:19:45 2025

@author: PERSONAL
"""

#la funcion import random es para generar numeros aletorios
import random

opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"}

while True:           
    print("Elige una opcion: 1=Piedra, 2=Papel, 3=Tijera")
    try:
        #la variable usr significa usuario 
        usr = int(input("Ingresa un numero: "))
        if usr not in opciones:
            print("Opción inválida. Intenta de nuevo")
            continue
    except ValueError:
        print("Debe ingresar un numero. Intenta de nuevo")
        continue
#varible pc es el computador donde dara un numero aleatoriamente
    pc = random.randint(1,3)
    print(f"Tú: {opciones[usr]}  -  PC: {opciones[pc]}")
    
    
    
    
    
    
    
    
    
    
    
    
    
