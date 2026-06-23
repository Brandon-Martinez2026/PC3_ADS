# -----------------
# Clase base Animal
# -----------------


class Animal:
    def __init__(self,nombre):
        self.nombre = nombre #Nombre del animal

    def sonido (self):
            pass #Metodo que sera sobreescrito por las clases hijas 

    def descripcion(self):
            return f"Soy un animal llamado {self.nombre}"


# -----------------
# Clase hija Perro
# -----------------

class Perro(Animal):
    def __init__(self, nombre,raza):
        super().__init__(nombre) #Se llama el constructor de Animal
        self.raza = raza #Atributo propio de la clase hija

    def sonido(self):
            return "guau guau" #sonido sobreescrito de la clase padre

    def descripcion(self):
            return f"Soy un perro llamado {self.nombre}, de raza {self.raza}"

# -----------------
# Clase hija Gato
# -----------------

class Gato(Animal):
    def __init__(self, nombre,color):
        super().__init__(nombre) #Se llama al constructor de la clase padre
        self.color = color #Atributo propio de gato

    def sonido (self):
            return "miau miau" #sonido del gato

    def descripcion(self):
            return f"Soy un gato llamado {self.nombre}, de color {self.color}"

# -----------------
# Funcion para probar las clases
# -----------------

def probar_animal(Animal):
    print(Animal.descripcion())
    print("sonido: ", Animal.sonido())