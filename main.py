"""
Sistema de Control de Notas
Actividad 20 - Actualización Tecnológica (SIS-2420)

Programa por consola con menú interactivo. Los registros se guardan en
datos/registros.txt con el formato: nombre,materia,nota
"""

import os

ARCHIVO = "datos/registros.txt"


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n================================")
    print("SISTEMA DE CONTROL DE NOTAS")
    print("================================")
    print("1. Registrar calificación")
    print("2. Mostrar calificaciones")
    print("3. Calcular promedio")
    print("4. Salir")


def leer_registros():
    """Lee el archivo y devuelve una lista de diccionarios."""
    registros = []
    if not os.path.exists(ARCHIVO):
        return registros

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea == "":
                continue
            partes = linea.split(",")
            if len(partes) != 3:
                continue
            nombre, materia, nota = partes
            try:
                registros.append({
                    "nombre": nombre,
                    "materia": materia,
                    "nota": float(nota),
                })
            except ValueError:
                continue
    return registros


def guardar_registro(nombre, materia, nota):
    """Agrega un registro al final del archivo."""
    os.makedirs(os.path.dirname(ARCHIVO), exist_ok=True)
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre},{materia},{nota}\n")


def pedir_nota():
    """Pide una nota hasta que sea un número entre 0 y 100."""
    while True:
        texto = input("Nota: ").strip()
        try:
            nota = float(texto)
        except ValueError:
            print("Error: escribe solo números, por ejemplo 85.")
            continue
        if 0 <= nota <= 100:
            return nota
        print("Error: la nota debe estar entre 0 y 100.")


def registrar_calificacion():
    """Opción 1: registra una nueva calificación."""
    nombre = input("Nombre del estudiante: ").strip()
    materia = input("Materia: ").strip()

    if nombre == "" or materia == "":
        print("Error: el nombre y la materia no pueden estar vacíos.")
        return

    # Se quitan las comas para no romper el formato del archivo
    nombre = nombre.replace(",", " ")
    materia = materia.replace(",", " ")

    nota = pedir_nota()
    guardar_registro(nombre, materia, nota)
    print("Calificación registrada correctamente.")


def mostrar_calificaciones():
    """Opción 2: muestra todos los registros guardados."""
    registros = leer_registros()

    if len(registros) == 0:
        print("No existen registros.")
        return

    print("\n--- CALIFICACIONES REGISTRADAS ---")
    for i, r in enumerate(registros, start=1):
        print(f"{i}. {r['nombre']} - {r['materia']} - {r['nota']}")


def calcular_promedio():
    """Opción 3: calcula el promedio general de las notas."""
    registros = leer_registros()

    if len(registros) == 0:
        print("No existen registros para calcular el promedio.")
        return

    suma = 0
    for r in registros:
        suma += r["nota"]

    promedio = suma / len(registros)
    print(f"Promedio general: {promedio:.2f}")


def main():
    """Ciclo principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_calificacion()
        elif opcion == "2":
            mostrar_calificaciones()
        elif opcion == "3":
            calcular_promedio()
        elif opcion == "4":
            print("Gracias por usar el sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Elige un número del 1 al 4.")


if __name__ == "__main__":
    main()