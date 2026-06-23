from figuras import Rectangulo, Circulo, probar_figura

def main():
    # Se crea el bucle para realizar el menu
    while True:
        menu = """
Area y perimetro de figuras
1 - Rectangulo
2 - Circulo
3 - Salir
Ingresa una opcion: """
        # Se solciita la opcion para el menu
        opcion = input(menu)
        #Se ejecuta la opcion 1
        if opcion == '1':
            base = float(input("Ingrese base: "))
            altura = float(input("Ingrese Altura: "))
            r = Rectangulo(base,altura)
            probar_figura(r)
        #Se ejecuta la opcion 2
        elif opcion == '2':
            radio = float(input("Ingrese radio: "))
            c = Circulo(radio)
            probar_figura(c)
        #Se ejecuta la opcion 3
        elif opcion == '3':
            print("Cerrando sistema...")
            break
        else:
            print('Opcion incorrecta')
#Inicia el metodo main
if __name__ == '__main__':
    main()