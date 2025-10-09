# Practica 5. Patrones de diseño

class Logger:
    #Creamos un atributode clase donde se guarda la unica instancia
    _instancia = None

    #__new__ es el metodo que controla la creacion del objetoantes de init
    #. Sirve para asegurarnos de que solo exista una unica instancia de la clase Looger
    def __new__(cls, *args, **kwargs):
        #**kwargs permite cualquier cantidad de parametros con nombre.
        #*args es un argumento posicional que permite recibir multiples parametros 
        #Validar si existe o no la instancia aun:
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            # Agregando un atributo "archivo" que apunta a un archivo fisico
            # "a" significa append = Todo lo que se escriba se agrega a el final del archivo.
            cls._instancia.archivo = open("app.log", "a")
        return cls._instancia # Devolvernos siempre la misma instancia
    

    def log(self, mensaje):
        #Simulando un registro de logs
        self.archivo.write(mensaje)
        self.archivo.flush() #Metodo para guardar en el disco

logger1 = Logger() # Creamos la primera y unica instancia 
logger2 = Logger() # Devolver la misma insatncia, sin crear una nueva

logger1.log("Inicio de sesion en la aplicaccion")
logger2.log("El usuario se autentifico")

# Comprobar que son el mismo objeto de memoria
print(logger1 is logger2) #Devuelve true o false

# Actividad de la practica
#
class Presidente:
    _instancia = None
    def __new__(cls, nombre):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.nombre = nombre
            cls._instancia.historial = []
        return cls._instancia
    
    def accion(self, accion):
        evento = f"{self.nombre} {accion}"
        self.historial.append(evento)
        print(evento)

p1 = Presidente ("AMLO")
p2 = Presidente ("Peña Nieto")
p3 = Presidente ("Fox")

p1.accion("Firmo decreto")
p2.accion("Visito España")
p3.accion("Aprobo presupuesto")

print("\n Historial del prsidente:")
print(p1.historial)

#Validacion del singelton
print(p1 is p2 is p3)


# 1.¿ Que pasaria si eliminamos la verificacion if cls.__ instancia is None en el metodo new?
#Se crearian nuevas instancias y por ende dejaria de ser un Singleton.

# 2.¿ Que significa el "True" en p1 is p2 is p3 en el contexto del metodo singleton? 
# Que los tres son la misma Instancia

# 3. Es buena idea usra singleton para todo lo que sea global ? Menciona un ejemplo donde seria recomendable.
# No es muy recomendable
#Ejemplo: BD es mejor tener varias conexiones en una sola.