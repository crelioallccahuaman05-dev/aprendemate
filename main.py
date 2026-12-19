from clases.docente import Docente
from clases.estudiante import Estudiante
from servicios.gestion_aprendemate import SistemaAprendeMate


def leer_texto(mensaje):
    while True:
        dato=input(mensaje).strip()
        if dato:
            return dato
        print("El dato no puede estar vacío.")


def menu_estudiante(sistema,estudiante):
    while True:
        estudiante.mostrar_menu()
        op=input("Opción: ").strip()
        if op=="1":
            for t in sistema.listar_temas():
                print(f"\n{t['codigo']}. {t['titulo']} ({t['grado']})")
                print("Descripción:",t["descripcion"])
                print("Teoría:",t["teoria"])
        elif op=="2":
            for t in sistema.listar_temas():
                print(f"{t['codigo']}. {t['titulo']} ({t['grado']})")
            tema=sistema.buscar_tema(input("Código del tema: ").strip())
            if tema:
                sistema.resolver_tema(estudiante,tema)
            else:
                print("Tema no encontrado.")
        elif op=="3":
            sistema.mostrar_progreso(estudiante)
        elif op=="4":
            actual=input("Clave actual: ")
            nueva=input("Clave nueva: ")
            if estudiante.cambiar_clave(actual,nueva):
                sistema.bd.ejecutar("UPDATE usuarios SET clave=? WHERE usuario=?",
                                    (nueva,estudiante.usuario))
                print("Contraseña actualizada.")
            else:
                print("No se pudo cambiar la contraseña.")
        elif op=="0":
            break
        else:
            print("Opción no válida.")
        input("\nENTER para continuar...")


def menu_docente(sistema,docente):
    while True:
        docente.mostrar_menu()
        op=input("Opción: ").strip()
        if op=="1":
            ok,msg=sistema.registrar_estudiante(
                leer_texto("Código: "),leer_texto("Nombre: "),
                leer_texto("Usuario: "),leer_texto("Contraseña: "),
                leer_texto("Grado: "))
            print(msg)
        elif op=="2":
            filas=sistema.listar_estudiantes()
            if not filas: print("No hay estudiantes registrados.")
            for x in filas:
                print(f"{x['codigo']} | {x['nombre']} | {x['usuario']} | {x['grado']}")
        elif op=="3":
            codigo=sistema.registrar_tema(
                leer_texto("Título: "),leer_texto("Grado: "),
                leer_texto("Descripción: "),leer_texto("Teoría: "))
            print("Tema registrado con código",codigo)
        elif op=="4":
            for t in sistema.listar_temas():
                print(f"{t['codigo']} | {t['titulo']} | {t['grado']}")
        elif op=="5":
            for t in sistema.listar_temas():
                print(f"{t['codigo']} | {t['titulo']}")
            codigo=leer_texto("Código del tema: ")
            enunciado=leer_texto("Enunciado: ")
            alternativas={letra:leer_texto(f"Alternativa {letra}: ")
                          for letra in ("A","B","C","D")}
            respuesta=input("Alternativa correcta (A/B/C/D): ").strip().upper()
            while respuesta not in alternativas:
                respuesta=input("Ingrese A, B, C o D: ").strip().upper()
            explicacion=leer_texto("Explicación: ")
            print("Ejercicio agregado." if sistema.agregar_ejercicio(
                codigo,enunciado,alternativas,respuesta,explicacion)
                else "No se encontró el tema.")
        elif op=="6":
            sistema.mostrar_resultados()
        elif op=="7":
            actual=input("Clave actual: ")
            nueva=input("Clave nueva: ")
            if docente.cambiar_clave(actual,nueva):
                sistema.bd.ejecutar("UPDATE usuarios SET clave=? WHERE usuario=?",
                                    (nueva,docente.usuario))
                print("Contraseña actualizada.")
            else:
                print("No se pudo cambiar la contraseña.")
        elif op=="0":
            break
        else:
            print("Opción no válida.")
        input("\nENTER para continuar...")


def ejecutar():
    sistema=SistemaAprendeMate.crear_sistema()
    try:
        while True:
            print("\n"+"="*52)
            print(" APRENDEMATE - REFORZAMIENTO EN MATEMÁTICA")
            print("="*52)
            print("1. Iniciar sesión\n0. Salir")
            op=input("Opción: ").strip()
            if op=="0":
                print("Hasta pronto.")
                break
            elif op=="1":
                usuario=input("Usuario: ").strip()
                clave=input("Contraseña: ").strip()
                persona=sistema.autenticar(usuario,clave)
                if persona is None:
                    print("Credenciales incorrectas.")
                elif isinstance(persona,Docente):
                    print("Bienvenido(a),",persona.nombre)
                    menu_docente(sistema,persona)
                elif isinstance(persona,Estudiante):
                    print("Bienvenido(a),",persona.nombre)
                    menu_estudiante(sistema,persona)
            else:
                print("Opción no válida.")
    finally:
        sistema.bd.cerrar()


if __name__=="__main__":
    ejecutar()
