#Practica 1 Clases, Objetos y atributos
# Una clase es una plantilla o un molde que definecomo sera un objeto"

class Persona:
    def __init__(self, nombre, edad):#Constructor de una clase
      self.nombre = nombre
      self.edad = edad

    def presentarse(self):
        print(f"Hola mi nombre es {self.nombre} y tengo {self.edad} años")
    
    def cumplir_anios(self):
        self.edad += 1
        print(f"Esta persona cumplió : {self.edad}")





#Un objeto es una instancia creada a partir de una clase
#Crear un objeto que pertenece a una clase 
estudiante1 = Persona("Juan",19)
estudiante2 = Persona("Pablo",19)

estudiante1.presentarse()
estudiante1.cumplir_anios()

#Paso 1 agrega un metodo cumplir_anios que aumente en 1 la edad

#INSTANCIA 
#Cada objeto creado de una clase es una instancia
#Podemos tener varias instancias que coexistan con sus propios datos 
#Objeto = Instancia de la clase.
#Cada vez que se crea un objeto con Clase() se obtiene una instancia independiente
#aunque vengan de la misma clase. 

# Abstracción:
#Representar solo lo importante del mundo real, ocultando detalles inecesarios 

class automovil:
    def ___init___(self, marca):
        self.marca = marca
    
    def arrancar(self):
        print(f"{self.marca} arrancó")

#Crear un objeto auto y asignar una marca
auto1 = automovil("Honda")
auto1.arrancar()
#Abstraccion: Nos centramos solo en lo que importa (accion)
#que es arrancar el automovil, ocultando detalles internos
#como motor, transmision, tipo_combustible.
#Enfoque solo en la accion del objet.
#Objetivo es hacer el codigo mas limpio y facil de usar 

#Practica 1.2
#Crear una clase mascotas
#agregar minimo 4 atributos 
#Definir al menos 4 metodos diferentes.
#Crear2 instancias de la clase 
#Llamar los metodos y aplicar la abstracción. (agregar un atributo innecesario)

class Pets:
    def ___init___(self, anios, raza, color, hijos_masc):
        self.anios = anios
        self.raza = raza
        self.color = color
        self.hijos_masc = hijos_masc

    def edad(self):
        print(f"Tengo: {self.anios}")
        self.anios -= 1
        print(f"El año pasado cumpli: {self.anios} años")
    
    def tipo(self):
        self.raza(input("Cual crees que es mi raza: "))

        if self.raza != "Chihuha":
           print("OH no estas equivocado")
           
           print(f"Soy: {self.raza}")
        print(f"Muchos me subestiman por mi tamaño pero soy increible:({self.raza})")
    
    def pelo(self):
        print(f"El pelo que tengo es del color {self.color}")




    
