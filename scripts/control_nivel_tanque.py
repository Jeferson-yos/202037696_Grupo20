"""Control de nivel de un tanque con bomba (aporte de Estudiante 2).

Integracion Tarea 5 - el archivo original no tenia indentacion ni
extension .py; normalizado bajo PEP 8 por el Auditor PEP 8.
"""

NIVEL_INICIAL_PCT = 10
NIVEL_MINIMO_PCT = 15
NIVEL_MAXIMO_PCT = 85
MAX_CICLOS = 50  # limite de muestreo (evita un bucle infinito)


def controlar_nivel(nivel=NIVEL_INICIAL_PCT, max_ciclos=MAX_CICLOS):
    """Simula el lazo de control del tanque y devuelve el nivel final."""
    monitoreo = True
    ciclo = 0
    while monitoreo and ciclo < max_ciclos:
        if nivel in (0, 100):
            print("ERROR: Falla de lectura")
            monitoreo = False
        elif nivel < NIVEL_MINIMO_PCT:
            print("Control: Bomba encendida")
            nivel += 5
        elif nivel <= NIVEL_MAXIMO_PCT:
            print("Control: Normal")
            nivel += 2
        else:
            print("Control: Bomba apagada")
            nivel -= 4
        ciclo += 1
    return nivel


if __name__ == "__main__":
    controlar_nivel()
