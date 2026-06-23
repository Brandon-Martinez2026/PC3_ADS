# Importaciones de las clases perro,gato y probar_animal
from animales import Perro,Gato,probar_animal
#Se define la funcion main
def main():
    #Se crea el bucle para realizar el menu
    while True:
        menu = """
Programa de animales
1 - Crear Perro
2 - Crear Gato
3 - Salir
Ingresa una opcion: """
        #Se solciita la opcion para el menu
        opcion = input(menu)
        #Crea el perro
        if opcion == "1":
            nombre = input("Ingresa el nombre del perro ")
            raza = input("Ingresa la raza del perro ")
            perro1 = Perro(nombre,raza)
            probar_animal(perro1)
        #Crea el gato
        elif opcion == "2":
            nombre = input("Ingresa el nombre del gato ")
            color = input("Ingresa el color del gato ")
            gato1 = Gato(nombre, color)
            probar_animal(gato1)
            #Cierra el programa
        elif opcion == "3":
            print("Cerrando sistema...")
            break
        else:
            print("Opcion incorrecta")
#Ejecuta el main
if __name__ == "__main__":
    main()