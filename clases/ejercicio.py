class Ejercicio:
    def __init__(self, codigo, enunciado, alternativas, respuesta, explicacion):
        self.codigo = str(codigo)
        self.enunciado = enunciado
        self.alternativas = dict(alternativas)
        self.respuesta = respuesta.upper()
        self.explicacion = explicacion

    def es_correcta(self, opcion):
        return opcion.strip().upper() == self.respuesta

    def __str__(self):
        return f"{self.codigo}: {self.enunciado}"

    def __eq__(self, otro):
        return isinstance(otro, Ejercicio) and self.codigo == otro.codigo
