class Persona:
    def __init__(self,nombre="",edad= 0,dpi=""):
        self._nombre = nombre 
        self._edad = edad
        self._dpi = dpi

    # GEtter y Setter

    def get_nombre(self):
        return self._nombre

    def get_edad(self):
        return self._edad

    def get_dpi(self):
        return self._dpi

    def set_nombre (self,nombre):
        if nombre.strip() and nombre.replace(" ","").isalpha():
            self._nombre = nombre
        else: print("Error: El nombre debe contener solo letras y no debe estar vacio. ")

    def set_edad(self,edad):
        #Validar que el numero sea entero y positivo
        if isinstance(edad,int) and edad >= 0:
            self.edad = edad
        else:
            print("Error: la edad deber ser un numero entero positiva ")

    def set_dpi(self,dpi):
        #Validar que el dpi tenga solo digitos y 13 caracteres 
        if dpi.isdigit() and len(dpi) == 13:
            self.dpi = dpi
        else: print("Error: El DPI debe tener 13 digitos numericos ")

#Metodos adicionales 

    def mostrar(self):
        """Muestra los datos de la persona."""
        print(f"Nombre: {self._nombre}")
        print(f"Edad: {self._edad}")
        print(f"DPI: {self._dpi}")


    def esMayorDeEdad(self):
        """Devuelve True si es mayor de edad, false si no."""
        return self._edad >=18

#Crear objeto persona vacio 
p1= Persona()

#Asignar valores usando setters
p1.set_nombre("Brandon")
p1.set_edad(20)
p1.set_dpi("1234567890123")

#Mostrar los datos
p1.mostrar()

#Verifica si es mayor de edad
print("Es mayor de edad?: ",p1.esMayorDeEdad())

#Crear objeto con valores iniciales 
p2 = Persona(nombre="Carlos",edad=17,dpi="1297312837212")
p2.mostrar()
print("Es mayor de edad?: ",p2.esMayorDeEdad)