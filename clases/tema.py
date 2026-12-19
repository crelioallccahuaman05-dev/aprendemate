class Tema:
    def __init__(self, codigo, titulo, grado, descripcion, teoria=""):
        self.codigo = str(codigo)
        self.titulo = titulo
        self.grado = grado
        self.descripcion = descripcion
        self.teoria = teoria
        self.ejercicios = []

    def agregar_ejercicio(self, ejercicio):
        if ejercicio not in self.ejercicios:
            self.ejercicios.append(ejercicio)
            return True
        return False

    def __len__(self):
        return len(self.ejercicios)

    def __str__(self):
        return f"{self.codigo}. {self.titulo} ({self.grado}) - {len(self)} ejercicios"

    def __eq__(self, otro):
        return isinstance(otro, Tema) and self.codigo == otro.codigo
