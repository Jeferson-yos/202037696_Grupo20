"""Control de temperatura de un autoclave de alimentos (sensor MAX31855).

Tarea 2 - Escenario 1. Autor: Cristhian Camilo Arenas Londono.
Logica del fabricante:
    T < 115 C           -> calentar (resistencia encendida)
    115 C <= T <= 121 C -> fase estable de esterilizacion
    121 C < T <= 130 C  -> enfriar (valvula de alivio)
    T > 130 C           -> parada de emergencia
"""

TEMPERATURA_INICIAL_C = 100
LIMITE_CALENTAR_C = 115
LIMITE_ESTABLE_C = 121
LIMITE_CRITICO_C = 130
MAX_CICLOS = 30  # limite de muestreo (evita un bucle infinito)


def controlar_autoclave(temperatura=TEMPERATURA_INICIAL_C,
                        max_ciclos=MAX_CICLOS):
    """Simula el lazo de control y devuelve la temperatura final."""
    sistema_activo = True
    ciclo = 0
    while sistema_activo and ciclo < max_ciclos:
        if temperatura > LIMITE_CRITICO_C:
            print("ALERTA CRITICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura < LIMITE_CALENTAR_C:
            print("Estado: Calentando autoclave")
            temperatura += 2
        elif temperatura <= LIMITE_ESTABLE_C:
            print("Estado: Fase estable de esterilizacion")
            temperatura += 1
        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3
        ciclo += 1
    if ciclo == max_ciclos:
        print("Limite de ciclos de muestreo alcanzado.")
    return temperatura


if __name__ == "__main__":
    controlar_autoclave()
