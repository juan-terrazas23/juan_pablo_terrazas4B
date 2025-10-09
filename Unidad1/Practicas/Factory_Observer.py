# Producto base
# Ejemplo Factory
class Tortilla:
    def preparar(self):
        pass

# Productos concretos
class TortillaMaiz(Tortilla):
    def preparar(self):
        return "Preparando tortilla de maíz"

class TortillaHarina(Tortilla):
    def preparar(self):
        return "Preparando tortilla de harina"

# Fábrica
class TortillaFactory:
    @staticmethod
    def crear_tortilla(tipo):
        if tipo == "maiz":
            return TortillaMaiz()
        elif tipo == "harina":
            return TortillaHarina()
        else:
            raise ValueError("Tipo de tortilla desconocido")

# Uso
t1 = TortillaFactory.crear_tortilla("maiz")
print(t1.preparar())

t2 = TortillaFactory.crear_tortilla("harina")
print(t2.preparar())




# Sujeto
class Horno:
    def __init__(self):
        self._temperatura = 0
        self._observadores = []

    def agregar_observador(self, observador):
        self._observadores.append(observador)

    def quitar_observador(self, observador):
        self._observadores.remove(observador)

    def notificar(self):
        for obs in self._observadores:
            obs.actualizar(self._temperatura)

    def cambiar_temperatura(self, nueva_temp):
        print(f"Temperatura cambiada a {nueva_temp}°C")
        self._temperatura = nueva_temp
        self.notificar()

# Observadores
class Alarma:
    def actualizar(self, temperatura):
        if temperatura > 250:
            print("¡Alarma! Temperatura demasiado alta.")

class Registro:
    def actualizar(self, temperatura):
        print(f"Registrando temperatura: {temperatura}°C")

# Uso
horno = Horno()
horno.agregar_observador(Alarma())
horno.agregar_observador(Registro())

horno.cambiar_temperatura(200)
horno.cambiar_temperatura(260)