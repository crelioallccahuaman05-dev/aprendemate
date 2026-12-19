from .persona import Persona


class Docente(Persona):
    def __init__(self, codigo, nombre, usuario, clave, especialidad="Matemática"):
        super().__init__(codigo, nombre, usuario, clave)
        self.especialidad = especialidad

    def mostrar_menu(self):
        print("\n--- MENÚ DOCENTE ---")
        print("1. Registrar estudiante")
        print("2. Listar estudiantes")
        print("3. Registrar tema")
        print("4. Listar temas")
        print("5. Agregar ejercicio")
        print("6. Ver resultados")
        print("7. Cambiar contraseña")
        print("0. Cerrar sesión")

    def mostrar_informacion(self):
        return f"Docente: {self.nombre} | Especialidad: {self.especialidad}"
