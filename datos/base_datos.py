import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).resolve().parents[1] / "aprendemate.db"


class BaseDatos:
    """Administra la conexión SQLite y las operaciones de persistencia."""
    def __init__(self, nombre=DB_NAME):
        self.conexion = sqlite3.connect(str(nombre))
        self.conexion.row_factory = sqlite3.Row
        self.conexion.execute("PRAGMA foreign_keys = ON")
        self.crear_tablas()
        self.crear_docente_inicial()
        self.crear_estudiantes_iniciales()

    def crear_tablas(self):
        with self.conexion:
            self.conexion.executescript("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, codigo TEXT UNIQUE NOT NULL,
                    nombre TEXT NOT NULL, usuario TEXT UNIQUE NOT NULL, clave TEXT NOT NULL,
                    rol TEXT NOT NULL CHECK(rol IN ('docente','estudiante')),
                    grado TEXT, especialidad TEXT
                );
                CREATE TABLE IF NOT EXISTS temas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, codigo TEXT UNIQUE NOT NULL,
                    titulo TEXT NOT NULL, grado TEXT NOT NULL, descripcion TEXT, teoria TEXT
                );
                CREATE TABLE IF NOT EXISTS ejercicios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, codigo TEXT UNIQUE NOT NULL,
                    tema_id INTEGER NOT NULL, enunciado TEXT NOT NULL,
                    alternativa_a TEXT NOT NULL, alternativa_b TEXT NOT NULL,
                    alternativa_c TEXT NOT NULL, alternativa_d TEXT NOT NULL,
                    respuesta TEXT NOT NULL, explicacion TEXT,
                    FOREIGN KEY(tema_id) REFERENCES temas(id) ON DELETE CASCADE
                );
                CREATE TABLE IF NOT EXISTS resultados (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, estudiante_id INTEGER NOT NULL,
                    tema_id INTEGER NOT NULL, correctas INTEGER NOT NULL, total INTEGER NOT NULL,
                    porcentaje REAL NOT NULL, fecha TEXT NOT NULL,
                    FOREIGN KEY(estudiante_id) REFERENCES usuarios(id),
                    FOREIGN KEY(tema_id) REFERENCES temas(id)
                );
            """)

    def crear_docente_inicial(self):
        fila = self.conexion.execute(
            "SELECT id FROM usuarios WHERE usuario = ?", ("docente",)
        ).fetchone()
        if fila is None:
            self.conexion.execute(
                "INSERT INTO usuarios(codigo,nombre,usuario,clave,rol,especialidad) VALUES(?,?,?,?,?,?)",
                ("D001", "Docente Administrador", "docente", "1234", "docente", "Matemática")
            )
            self.conexion.commit()

    def crear_estudiantes_iniciales(self):
        """Registra los diez estudiantes de ejemplo sin duplicarlos al reiniciar."""
        estudiantes = [
            ("EST001", "Juan"),
            ("EST002", "Elvis"),
            ("EST003", "Flor"),
            ("EST004", "Karina"),
            ("EST005", "Pedro"),
            ("EST006", "Luz"),
            ("EST007", "Leydy"),
            ("EST008", "Matias"),
            ("EST009", "Cielo"),
            ("EST010", "Mario"),
        ]
        with self.conexion:
            for codigo, nombre in estudiantes:
                usuario = nombre.lower()
                existe = self.conexion.execute(
                    "SELECT id FROM usuarios WHERE codigo = ? OR usuario = ?",
                    (codigo, usuario)
                ).fetchone()
                if existe is None:
                    self.conexion.execute(
                        """INSERT INTO usuarios
                           (codigo,nombre,usuario,clave,rol,grado)
                           VALUES(?,?,?,?,?,?)""",
                        (codigo, nombre, usuario, "1234", "estudiante", "1.° secundaria")
                    )

    def cerrar(self):
        self.conexion.close()

    def ejecutar(self, sql, parametros=()):
        cursor = self.conexion.execute(sql, parametros)
        self.conexion.commit()
        return cursor

    def consultar(self, sql, parametros=()):
        return self.conexion.execute(sql, parametros).fetchall()
