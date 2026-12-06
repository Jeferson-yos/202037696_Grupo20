"""Procesamiento de angulos de los servomotores de un brazo robotico.

Integracion Tarea 5 - normalizado bajo PEP 8 por el Auditor PEP 8.
"""

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(angulos=ANGULOS_EJE_ROBOT):
    """Convierte los angulos flotantes a enteros en una sola pasada."""
    return [int(angulo) for angulo in angulos]


if __name__ == "__main__":
    resultado = procesar_coordenadas_servo()
    print(f"Angulos procesados: {len(resultado)}")
