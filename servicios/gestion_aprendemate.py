import sqlite3
from datetime import datetime

from clases.docente import Docente
from clases.estudiante import Estudiante
from datos.base_datos import BaseDatos


class SistemaAprendeMate:
    total_sesiones = 0

    def __init__(self, base_datos=None):
        self.bd = base_datos or BaseDatos()
        self.cargar_temas_iniciales()

    @classmethod
    def crear_sistema(cls):
        return cls()

    @staticmethod
    def validar_opcion(opcion, opciones):
        return opcion.strip() in opciones

    def cargar_temas_iniciales(self):
        # Crea o actualiza el contenido base sin duplicar temas ni ejercicios.
        tema_enteros = self.bd.conexion.execute(
            "SELECT codigo FROM temas WHERE titulo=?",
            ("Operaciones con números enteros",)
        ).fetchone()
        if tema_enteros is None:
            codigo_enteros = self.registrar_tema(
                "Operaciones con números enteros", "1.° secundaria",
                "Adición, sustracción, multiplicación y división de enteros.",
                "Los números enteros incluyen positivos, negativos y cero. "
                "Al sumar signos diferentes se restan los valores absolutos."
            )
        else:
            codigo_enteros = tema_enteros["codigo"]

        tema_ecuaciones = self.bd.conexion.execute(
            "SELECT codigo FROM temas WHERE titulo=?",
            ("Ecuaciones de primer grado",)
        ).fetchone()
        descripcion = (
            "Concepto, elementos, lenguaje algebraico, propiedades de la igualdad, "
            "transposición de términos y resolución de ecuaciones lineales con una incógnita."
        )
        teoria = (
            "ECUACIONES DE PRIMER GRADO CON UNA INCÓGNITA\n\n"
            "1. Concepto: una ecuación es una igualdad matemática que contiene una o más incógnitas. "
            "Es de primer grado cuando la incógnita tiene exponente uno. Su forma general es ax + b = 0, "
            "donde a y b son números reales y a es distinto de cero.\n\n"
            "2. Elementos: el signo igual (=) separa el primer y segundo miembro; la incógnita es el valor "
            "desconocido (por ejemplo, x); los coeficientes son los números que multiplican a la incógnita; "
            "los términos independientes son los números sin incógnita.\n\n"
            "3. Propiedades de la igualdad: se puede sumar o restar la misma cantidad en ambos miembros; "
            "también se puede multiplicar o dividir ambos miembros por un mismo número distinto de cero. "
            "Estas operaciones conservan la igualdad.\n\n"
            "4. Pasos para resolver: (a) eliminar paréntesis aplicando la propiedad distributiva; "
            "(b) reducir términos semejantes; (c) reunir los términos con x en un miembro y los números "
            "en el otro, realizando la misma operación en ambos lados; (d) dividir entre el coeficiente "
            "de x; (e) comprobar el resultado sustituyendo el valor hallado en la ecuación original.\n\n"
            "5. Ejemplo 1: x + 7 = 15. Restamos 7 a ambos miembros: x = 15 - 7; por tanto x = 8. "
            "Comprobación: 8 + 7 = 15.\n\n"
            "6. Ejemplo 2: 3x - 5 = 16. Sumamos 5: 3x = 21. Dividimos entre 3: x = 7. "
            "Comprobación: 3(7) - 5 = 16.\n\n"
            "7. Ejemplo 3: 2(x + 3) = 14. Aplicamos distributiva: 2x + 6 = 14. Restamos 6: "
            "2x = 8. Dividimos entre 2: x = 4.\n\n"
            "8. Clasificación según sus soluciones: compatible determinada, cuando tiene una solución; "
            "compatible indeterminada, cuando tiene infinitas soluciones; e incompatible, cuando no tiene solución.\n\n"
            "9. Aplicaciones: permite resolver situaciones de edades, compras, cantidades, perímetros, "
            "repartos y problemas donde se desconoce un valor. Para plantear un problema, se define la "
            "incógnita, se expresa la situación mediante una igualdad, se resuelve y se interpreta la respuesta."
        )
        if tema_ecuaciones is None:
            codigo_ecuaciones = self.registrar_tema(
                "Ecuaciones de primer grado", "2.° secundaria", descripcion, teoria
            )
        else:
            codigo_ecuaciones = tema_ecuaciones["codigo"]
            self.bd.ejecutar(
                "UPDATE temas SET descripcion=?, teoria=? WHERE codigo=?",
                (descripcion, teoria, codigo_ecuaciones)
            )

        ejercicios = [
            (codigo_enteros, "¿Cuánto es (-8) + 13?", {"A": "5", "B": "-5", "C": "21", "D": "-21"}, "A", "Los signos son diferentes: 13 - 8 = 5."),
            (codigo_enteros, "¿Cuánto es (-4) × 6?", {"A": "24", "B": "-24", "C": "2", "D": "-2"}, "B", "El producto de signos diferentes es negativo."),
            (codigo_ecuaciones, "Resuelve: x + 7 = 15", {"A": "22", "B": "7", "C": "8", "D": "9"}, "C", "Restamos 7 en ambos miembros: x = 15 - 7 = 8."),
            (codigo_ecuaciones, "Resuelve: x - 9 = 4", {"A": "13", "B": "-5", "C": "5", "D": "12"}, "A", "Sumamos 9 en ambos miembros: x = 4 + 9 = 13."),
            (codigo_ecuaciones, "Resuelve: 3x = 24", {"A": "6", "B": "8", "C": "21", "D": "27"}, "B", "Dividimos ambos miembros entre 3: x = 24 / 3 = 8."),
            (codigo_ecuaciones, "Resuelve: 2x + 5 = 17", {"A": "5", "B": "11", "C": "6", "D": "7"}, "C", "Restamos 5: 2x = 12. Dividimos entre 2: x = 6."),
            (codigo_ecuaciones, "Resuelve: 5x - 10 = 15", {"A": "1", "B": "3", "C": "5", "D": "7"}, "C", "Sumamos 10: 5x = 25. Dividimos entre 5: x = 5."),
            (codigo_ecuaciones, "Resuelve: 4(x + 2) = 24", {"A": "4", "B": "6", "C": "8", "D": "10"}, "A", "Aplicamos distributiva: 4x + 8 = 24. Entonces 4x = 16 y x = 4."),
            (codigo_ecuaciones, "Resuelve: 2x + 3 = x + 9", {"A": "3", "B": "6", "C": "9", "D": "12"}, "B", "Restamos x y 3: x = 9 - 3 = 6."),
            (codigo_ecuaciones, "¿Cuál es la solución de 7x = 0?", {"A": "7", "B": "1", "C": "0", "D": "-7"}, "C", "Dividimos entre 7: x = 0."),
            (codigo_ecuaciones, "Un número aumentado en 12 es 20. ¿Cuál es el número?", {"A": "8", "B": "12", "C": "20", "D": "32"}, "A", "Planteamos x + 12 = 20. Restamos 12: x = 8."),
            (codigo_ecuaciones, "El doble de un número es 30. ¿Cuál es el número?", {"A": "10", "B": "15", "C": "20", "D": "28"}, "B", "Planteamos 2x = 30. Dividimos entre 2: x = 15."),
        ]
        for codigo, enunciado, alternativas, respuesta, explicacion in ejercicios:
            tema = self.buscar_tema(codigo)
            existe = self.bd.conexion.execute(
                "SELECT id FROM ejercicios WHERE tema_id=? AND enunciado=?",
                (tema["id"], enunciado)
            ).fetchone()
            if existe is None:
                self.agregar_ejercicio(codigo, enunciado, alternativas, respuesta, explicacion)

    def autenticar(self, usuario, clave):
        fila = self.bd.conexion.execute(
            "SELECT * FROM usuarios WHERE usuario=? AND clave=?", (usuario,clave)
        ).fetchone()
        if not fila:
            return None
        SistemaAprendeMate.total_sesiones += 1
        if fila["rol"] == "docente":
            return Docente(fila["codigo"],fila["nombre"],fila["usuario"],
                           fila["clave"],fila["especialidad"] or "Matemática")
        return Estudiante(fila["codigo"],fila["nombre"],fila["usuario"],
                          fila["clave"],fila["grado"] or "")

    def registrar_estudiante(self,codigo,nombre,usuario,clave,grado):
        if len(clave) < 4:
            return False,"La contraseña debe tener al menos 4 caracteres."
        try:
            self.bd.ejecutar("""
                INSERT INTO usuarios(codigo,nombre,usuario,clave,rol,grado)
                VALUES(?,?,?,?,?,?)
            """,(codigo,nombre,usuario,clave,"estudiante",grado))
            return True,"Estudiante registrado correctamente."
        except sqlite3.IntegrityError:
            return False,"El código o nombre de usuario ya está registrado."

    def listar_estudiantes(self):
        return self.bd.consultar(
            "SELECT codigo,nombre,usuario,grado FROM usuarios WHERE rol='estudiante' ORDER BY nombre"
        )

    def registrar_tema(self,titulo,grado,descripcion,teoria):
        cantidad=self.bd.consultar("SELECT COUNT(*) AS n FROM temas")[0]["n"]
        codigo=f"T{cantidad+1:02d}"
        self.bd.ejecutar("""
            INSERT INTO temas(codigo,titulo,grado,descripcion,teoria)
            VALUES(?,?,?,?,?)
        """,(codigo,titulo,grado,descripcion,teoria))
        return codigo

    def listar_temas(self):
        return self.bd.consultar("SELECT * FROM temas ORDER BY id")

    def buscar_tema(self,codigo):
        return self.bd.conexion.execute(
            "SELECT * FROM temas WHERE codigo=?",(codigo,)
        ).fetchone()

    def listar_ejercicios(self,tema_id):
        return self.bd.consultar(
            "SELECT * FROM ejercicios WHERE tema_id=? ORDER BY id",(tema_id,)
        )

    def agregar_ejercicio(self,codigo_tema,enunciado,alternativas,respuesta,explicacion):
        tema=self.buscar_tema(codigo_tema)
        if tema is None:
            return False
        n=self.bd.consultar("SELECT COUNT(*) AS n FROM ejercicios")[0]["n"]
        codigo=f"E{n+1:02d}"
        self.bd.ejecutar("""
            INSERT INTO ejercicios
            (codigo,tema_id,enunciado,alternativa_a,alternativa_b,alternativa_c,
             alternativa_d,respuesta,explicacion)
            VALUES(?,?,?,?,?,?,?,?,?)
        """,(codigo,tema["id"],enunciado,alternativas["A"],alternativas["B"],
             alternativas["C"],alternativas["D"],respuesta,explicacion))
        return True

    def resolver_tema(self,estudiante,tema):
        ejercicios=self.listar_ejercicios(tema["id"])
        if not ejercicios:
            print("Este tema todavía no tiene ejercicios.")
            return
        aciertos=0
        for numero,e in enumerate(ejercicios,start=1):
            print(f"\n{numero}. {e['enunciado']}")
            for letra in ("A","B","C","D"):
                print(f"  {letra}) {e['alternativa_'+letra.lower()]}")
            opcion=input("Respuesta: ").strip().upper()
            while opcion not in ("A","B","C","D"):
                opcion=input("Ingrese A, B, C o D: ").strip().upper()
            if opcion==e["respuesta"]:
                print("¡Correcto!")
                aciertos+=1
            else:
                print("Incorrecto. Respuesta correcta:",e["respuesta"])
            print("Explicación:",e["explicacion"])
        total=len(ejercicios)
        porcentaje=aciertos/total*100
        usuario=self.bd.conexion.execute(
            "SELECT id FROM usuarios WHERE usuario=?",(estudiante.usuario,)
        ).fetchone()
        fecha=datetime.now().strftime("%d/%m/%Y %H:%M")
        self.bd.ejecutar("""
            INSERT INTO resultados(estudiante_id,tema_id,correctas,total,porcentaje,fecha)
            VALUES(?,?,?,?,?,?)
        """,(usuario["id"],tema["id"],aciertos,total,porcentaje,fecha))
        print(f"\nResultado: {aciertos}/{total} ({porcentaje:.1f}%)")

    def mostrar_progreso(self,estudiante):
        filas=self.bd.consultar("""
            SELECT r.fecha,t.titulo,r.correctas,r.total,r.porcentaje
            FROM resultados r
            JOIN usuarios u ON u.id=r.estudiante_id
            JOIN temas t ON t.id=r.tema_id
            WHERE u.usuario=? ORDER BY r.id DESC
        """,(estudiante.usuario,))
        if not filas:
            print("Todavía no tienes prácticas registradas.")
            return
        for r in filas:
            print(f"{r['fecha']} | {r['titulo']} | {r['correctas']}/{r['total']} | {r['porcentaje']:.1f}%")
        promedio=sum(r["porcentaje"] for r in filas)/len(filas)
        print(f"Promedio general: {promedio:.1f}%")

    def mostrar_resultados(self):
        filas=self.bd.consultar("""
            SELECT u.nombre,t.titulo,r.correctas,r.total,r.porcentaje,r.fecha
            FROM resultados r
            JOIN usuarios u ON u.id=r.estudiante_id
            JOIN temas t ON t.id=r.tema_id
            ORDER BY r.id DESC
        """)
        if not filas:
            print("No existen resultados registrados.")
        for r in filas:
            print(f"{r['fecha']} | {r['nombre']} | {r['titulo']} | "
                  f"{r['correctas']}/{r['total']} ({r['porcentaje']:.1f}%)")
