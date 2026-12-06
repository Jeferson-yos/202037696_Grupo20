"""Proteccion de un banco de baterias de 24 V (aporte de Estudiante 1).

Integracion Tarea 5 - el archivo original no tenia indentacion ni
extension .py; normalizado bajo PEP 8 por el Auditor PEP 8.
"""

VOLTAJE_INICIAL_V = 24.0
VOLTAJE_DESCARGA_V = 21.0
VOLTAJE_FLOTACION_MAX_V = 27.5
VOLTAJE_PELIGRO_V = 30.0
MAX_CICLOS = 50  # limite de muestreo (evita un bucle infinito)


def proteger_baterias(voltios=VOLTAJE_INICIAL_V, max_ciclos=MAX_CICLOS):
    """Simula el lazo de proteccion y devuelve el voltaje final."""
    chequeo_baterias = True
    ciclo = 0
    while chequeo_baterias and ciclo < max_ciclos:
        if voltios > VOLTAJE_PELIGRO_V:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < VOLTAJE_DESCARGA_V:
            print("Proteccion: Desconexion de carga por descarga")
            voltios += 1.0
        elif voltios <= VOLTAJE_FLOTACION_MAX_V:
            print("Proteccion: Sistema operativo en flotacion")
            voltios += 0.2
        else:
            print("Proteccion: Disipador termico activado")
            voltios -= 1.5
        ciclo += 1
    return round(voltios, 2)


if __name__ == "__main__":
    proteger_baterias()
