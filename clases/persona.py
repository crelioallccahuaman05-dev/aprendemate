from abc import ABC, abstractmethod


class Persona(ABC):
    """Clase abstracta que representa a cualquier usuario del sistema."""
    def __init__(self, codigo, nombre, usuario, clave):
        self.codigo = str(codigo)
        self.nombre = nombre.strip()
        self.usuario = usuario.strip()
        self.__clave = clave

    def verificar_clave(self, clave):
        return self.__clave == clave

    def cambiar_clave(self, actual, nueva):
        if self.verificar_clave(actual) and len(nueva) >= 4:
            self.__clave = nueva
            return True
        return False

    @abstractmethod
    def mostrar_menu(self):
        pass

    @abstractmethod
    def mostrar_informacion(self):
        pass

    def __str__(self):
        return self.mostrar_informacion()

    def __repr__(self):
        return f"{type(self).__name__}(codigo={self.codigo!r}, nombre={self.nombre!r})"
