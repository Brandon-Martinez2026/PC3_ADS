#BWMC 
#Se crea la clase universidad
class Universidad:
    def __init__(self,Nombre):
        self.Nombre = Nombre
#Se crea clase carrera
class Carrera:
    def carrera(self,especialidad):
        self.especialidad = especialidad
#Se crea clase estudiante
class Estudiante (Universidad,Carrera):
    def datos(self,nombre,edad):
        self.nombre = nombre 
        self.edad = edad
        #Imprime los datos del estudiante
        print(f"El nombre del estudiante es {self.nombre}, tiene {self.edad} años "
              f"su especialidad es {self.especialidad}. Estudia en la universidad {self.Nombre}")
        
#Crear objeto estudiante 
persona = Estudiante("Universidad del Valle ")
#Asignar la especilaidad 
persona.carrera("Ingenieria en Sistemas ")
#Asignar nombre y edad, e imprimir
persona.datos(nombre="Brandon",edad=19)