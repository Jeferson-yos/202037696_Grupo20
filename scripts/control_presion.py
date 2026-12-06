"""Control de presion de una red neumatica.

Integracion Tarea 5 - normalizado bajo PEP 8 por el Auditor PEP 8.
"""

PRESION_INICIAL_BAR = 1.0
PRESION_MINIMA_BAR = 2.0
PRESION_NOMINAL_MAX_BAR = 4.5
PRESION_CRITICA_BAR = 6.0
NUMERO_LECTURAS = 10


def controlar_presion(presion=PRESION_INICIAL_BAR,
                      numero_lecturas=NUMERO_LECTURAS):
    """Simula el lazo de control de presion y devuelve el valor final."""
    for _ in range(numero_lecturas):
        if presion >= PRESION_CRITICA_BAR:
            print("CRITICO: Ruptura inminente. Abortar.")
            break
        elif presion < PRESION_MINIMA_BAR:
            print("Accion: Inyectando presion a la red")
            presion += 0.5
        elif presion <= PRESION_NOMINAL_MAX_BAR:
            print("Accion: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Accion: Purga de emergencia abierta")
            presion -= 0.8
    return presion


if __name__ == "__main__":
    controlar_presion()
