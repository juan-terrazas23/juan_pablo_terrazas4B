
class Libro:
    def __init__(self, titulo, autor, año, codigo, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.año = año
        self.codigo = codigo
        self.disponible = disponible
    
    def mostrar_info(self):
        estado = "Dsiponible"if self.disponible else "Prestado"
        print(f"Libro: {self.titulo} - {self.autor} ({self.año}) | Código: {self.codigo} | Estado: {estado}")

    def marcar_como_prestado(self):
        self.disponible = False
        print(f"El libro: '{self.titulo}' ha sido marcado como prestado.")

    def marcar_como_disponible(self):
        self.disponible = True
        print(f"El libro: '{self.titulo}' ha sido marcado como disponible.")



class Usuario:
    def __init__(self, nombre, id_usuario, correo):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.correo = correo

    def mostrar_info(self):
        print(f"[Usuario] Nombre: {self.nombre} | ID: {self.id_usuario} | Correo: {self.correo}")

    def solicitar_prestamo(self, libro):
        if libro.disponible:
            print(f"{self.nombre} ha solicitado el libro '{libro.titulo}'.")
            libro.marcar_como_prestado()
        else:
            print(f"El libro '{libro.titulo}' no está disponible para préstamo.")



class Estudiante(Usuario):
    def __init__(self, nombre, id_usuario, correo, carrera, semestre):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.correo = correo
        self.carrera = carrera
        self.semestre = semestre

    def mostrar_info(self):
        print(
            f"[Estudiante] {self.nombre} | Carrera: {self.carrera} "
            f"| Semestre: {self.semestre} | Correo: {self.correo}"
        )


class Profesor(Usuario):
    def __init__(self, nombre, id_usuario, correo, departamento, tipo_contrato):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.correo = correo
        self.departamento = departamento
        self.tipo_contrato = tipo_contrato

    def mostrar_info(self):
        print(
            f"[Profesor] {self.nombre} | Departamento: {self.departamento} "
            f"| Contrato: {self.tipo_contrato} | Correo: {self.correo}"
        )


class Prestamo:
    def __init__(self, libro, usuario, fecha_prestamo, fecha_devolucion=None):
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo 
        self.fecha_devolucion = fecha_devolucion

    def registrar_prestamo(self):
        print(
            f"Préstamo registrado: '{self.libro.titulo}' a "
            f"{self.usuario.nombre} el {self.fecha_prestamo}"
        )
        self.libro.marcar_como_prestado()

    def devolver_libro(self, fecha_devolucion):
        self.fecha_devolucion = fecha_devolucion 
        self.libro.marcar_como_disponible()
        print(
            f"Libro devuelto: '{self.libro.titulo}' por "
            f"{self.usuario.nombre} el {self.fecha_devolucion}"
        )

libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967, "L001")


usuario1 = Usuario("Ana Torres", 1001, "ana@example.com")
est1 = Estudiante("Carlos Ruiz", 2001, "carlos@uni.edu", "Ingeniería", 5)
prof1 = Profesor("Dr. Elena Ríos", 3001, "elena@facultad.mx", "Física", "Tiempo completo")


print("\nInformación de usuarios:")
for u in [usuario1, est1, prof1]:
    u.mostrar_info()


print("\nSimulación de préstamo:")
prestamo1 = Prestamo(libro1, est1, "2025-10-07")
prestamo1.registrar_prestamo()


print("\nEstado del libro después del préstamo:")
libro1.mostrar_info()


print("\nDevolución del libro:")
prestamo1.devolver_libro("2025-10-08")


print("\nEstado final del libro:")
libro1.mostrar_info()