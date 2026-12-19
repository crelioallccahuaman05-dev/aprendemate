# APRENDEMATE

Sistema de reforzamiento académico en Matemática desarrollado en Python mediante Programación Orientada a Objetos (POO) y SQLite.

## Estructura del proyecto

```text
APRENDEMATE/
├── main.py
├── clases/
│   ├── persona.py
│   ├── estudiante.py
│   ├── docente.py
│   ├── tema.py
│   └── ejercicio.py
├── servicios/
│   └── gestion_aprendemate.py
└── datos/
    └── base_datos.py
```

## Requisitos

- Python 3.10 o superior.
- No requiere instalar paquetes externos: utiliza `sqlite3` de la biblioteca estándar de Python.

## Ejecución

Desde la carpeta del proyecto, ejecuta:

```powershell
python main.py
```

La base de datos SQLite se crea automáticamente cuando se ejecuta la aplicación.
