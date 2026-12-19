from .persona import Persona


class Estudiante(Persona):
    def __init__(self, codigo, nombre, usuario, clave, grado):
        super().__init__(codigo, nombre, usuario, clave)
        self.grado = grado
        self.__historial = []

    @property
    def historial(self):
        return tuple(self.__historial)

    def agregar_intento(self, intento):
        self.__historial.append(intento)

    def mostrar_menu(self):
        print("\n--- MENÚ ESTUDIANTE ---")
        print("1. Consultar temas")
        print("2. Resolver ejercicios")
        print("3. Ver mi progreso")
        print("4. Cambiar contraseña")
        print("0. Cerrar sesión")

    def mostrar_informacion(self):
        return f"Estudiante: {self.nombre} | Código: {self.codigo} | Grado: {self.grado}"

    def __len__(self):
        return len(self.__historial)
