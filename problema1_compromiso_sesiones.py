"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación
Fase 5 - Evaluación Final POA
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes
Autor: ODIN ALVAREZ
"""

def calcular_compromiso(duracion, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """Recorre las sesiones y muestra el ID y la clasificación."""
    print("\nINFORME DE COMPROMISO DE SESIONES")
    print("-" * 42)
    print(f'{"ID del cliente":<18}{"Clasificación":<18}')
    print("-" * 42)

    for sesion in sesiones:
        identificacion = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = calcular_compromiso(duracion, clics)
        print(f"{identificacion:<18}{clasificacion:<18}")


def main():
    # Cada fila contiene: [ID del cliente, duración en segundos, clics]
    sesiones = [
        ["CLI001", 240, 12],
        ["CLI002", 45, 5],
        ["CLI003", 120, 2],
        ["CLI004", 150, 6],
        ["CLI005", 200, 4],
        ["CLI006", 300, 10]
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
