"""Filtro de ruido termico para un transductor RTD PT100 de caldera.

Tarea 4 - Escenario 2. Autor: Cristhian Camilo Arenas Londono.
Promedio movil acumulado en O(N) con itertools.accumulate.
"""

from itertools import accumulate

# Restricciones físicas (IEC 60751 para PT100; límite de proceso asumido)
RANGO_MIN_PT100_C = -200.0
RANGO_MAX_PT100_C = 850.0
LIMITE_ALARMA_CALDERA_C = 118.0

TEMPERATURAS_CALDERA = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


def filtrar_ruido_termico_opt(temperaturas):
    """Devuelve el promedio acumulado de cada lectura en tiempo O(N)."""
    sumas = accumulate(temperaturas)
    return [suma / n for n, suma in enumerate(sumas, start=1)]


def evaluar_alertas(temperaturas, filtradas):
    """Clasifica las lecturas según las restricciones físicas de la planta."""
    fuera_de_rango = [
        t for t in temperaturas
        if not RANGO_MIN_PT100_C <= t <= RANGO_MAX_PT100_C
    ]
    sobre_limite = [
        t for t in temperaturas
        if LIMITE_ALARMA_CALDERA_C < t <= RANGO_MAX_PT100_C
    ]
    if fuera_de_rango:
        print(f"FALLA DE SENSOR: {len(fuera_de_rango)} lectura(s) fuera del "
              f"rango del PT100 ({RANGO_MIN_PT100_C} a "
              f"{RANGO_MAX_PT100_C} °C)")
    if sobre_limite:
        print(f"ALERTA DE SOBRETEMPERATURA: {len(sobre_limite)} lectura(s) "
              f"superan {LIMITE_ALARMA_CALDERA_C} °C")
    if filtradas[-1] > LIMITE_ALARMA_CALDERA_C:
        print(f"ALERTA CRÍTICA: temperatura filtrada {filtradas[-1]:.2f} °C")
    else:
        print(f"Temperatura filtrada estable: {filtradas[-1]:.2f} °C")
