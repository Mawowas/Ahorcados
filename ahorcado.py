import random
from time import sleep
import os

# ---------variables
juego = None #preguntar si inicia el juego
puntos = 0
intento = ""

palabras = [
    "tierra", "luz", "fuerte", "raton", "piedra", "llaves", "sombras", "nieve",
    "flor", "puente", "brisa", "hojas", "madera", "rio", "rocas", "naranja",
    "gafas", "arbol", "sol", "viento"
]

######################

def pregunta():
    #Pregunta al jugador si decide seguir jugando
    eleccion = input("\nDesea jugar?\nS= si\nN = no ")
    return eleccion.lower().strip() == "s"
    

def organizar_palabra(tamano, pal):
    # Organiza la palabra con su numero de letra
    cant = len(tamano)
    cant += 1
    for i in range(1, cant):
        print("", i, "|", end="")
    print('\n')

    for i in range(len(pal)):
        print("", pal[i], "|", end="")
    print('\n')

def contador():
    #contador de 5 segundos
    for i in range(5, 0, -1):
        print(f'\rLimpiando pantalla en: {i}s',"." * 2, end="", flush=True)
        sleep(1)

def borrar():
    #limpia la pantalla
    os.system('cls') #if os.name == 'net' else 'clear') (solo si se me ocurre usarlo en mac/linux)
#--------------- main
while pregunta() == True:
    copia = random.choice(palabras)
    print(copia)
    
    while intento != copia:
        print("\n")
        print("\ncantidad de letras: ", len(copia))
        intento = input("Ingrese la palabra: ")
        print("\n")
        organizar_palabra(copia, intento.upper())
        
        for i in range (min(len(copia), len(intento))):
            if copia[i] != intento[i].lower():
                print(" M |", end="")

            elif copia[i] == intento[i].lower():
                print(" B |", end="")

    print("\n" * 2 ,"Palabra correcta!")
    puntos +=  1
    print("cantidad de puntos: ", puntos)
    #pregunta()

print("\nEl juego termino.")
contador()
borrar()

    
    #print(copia[i], end=" ")


#1. verificar si la palabra es correcta
#2. devolver si la letra es correcta o esta mal.
#3. intentar que el numero de letra quede organizado con  el 2. (se puede hacer una funcion aparte con un for solo para devolver el numero)
#4. mostrar la palabra que puso el jugador alineado al 2. y 3.
#5. disfrutar