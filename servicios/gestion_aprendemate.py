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
        existe = self.bd.consultar("SELECT id FROM temas LIMIT 1")
        if existe:
            return
        t1 = self.registrar_tema(
            "Operaciones con números enteros","1.° secundaria",
            "Adición, sustracción, multiplicación y división de enteros.",
            "Los números enteros incluyen positivos, negativos y cero. "
            "Al sumar signos diferentes se restan los valores absolutos."
        )
        self.agregar_ejercicio(t1,"¿Cuánto es (-8) + 13?",
            {"A":"5","B":"-5","C":"21","D":"-21"},"A",
            "Los signos son diferentes: 13 - 8 = 5.")
        self.agregar_ejercicio(t1,"¿Cuánto es (-4) × 6?",
            {"A":"24","B":"-24","C":"2","D":"-2"},"B",
            "El producto de signos diferentes es negativo.")
        t2 = self.registrar_tema(
            "Ecuaciones de primer grado","2.° secundaria",
            "Resolución de ecuaciones con una incógnita.",
            "Para despejar x se realizan operaciones equivalentes en ambos miembros."
        )
        self.agregar_ejercicio(t2,"Si x + 7 = 15, ¿cuánto vale x?",
            {"A":"22","B":"7","C":"8","D":"9"},"C","x = 15 - 7 = 8.")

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
