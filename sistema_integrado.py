"""Sistema integrado del Grupo 20 - Lenguajes Interpretados (202037696).

Ejecuta en secuencia los modulos de control, diccionarios de datos y
optimizacion aportados por los integrantes del grupo.
"""

from diccionarios.diccionario_mppt import MAPA_MPPT_PHOCOS
from diccionarios.mapa_sdm630 import MAPA_SDM630
from diccionarios.registros_mpu6050 import MAPA_MPU6050
from optimizacion_t4.filtro_pt100_optimizado import (
    TEMPERATURAS_CALDERA,
    evaluar_alertas,
    filtrar_ruido_termico_opt,
)
from optimizacion_t4.procesamiento_servo import procesar_coordenadas_servo
from scripts.control_autoclave_max31855 import controlar_autoclave
from scripts.control_baterias import proteger_baterias
from scripts.control_nivel_tanque import controlar_nivel
from scripts.control_presion import controlar_presion


def ejecutar_sistema():
    """Corre una demostracion de cada modulo del repositorio."""
    print("=== 1. Scripts de control ===")
    print(f"Autoclave: {controlar_autoclave()} C")
    print(f"Presion: {controlar_presion():.2f} bar")
    print(f"Nivel del tanque: {controlar_nivel()} %")
    print(f"Banco de baterias: {proteger_baterias()} V")

    print("\n=== 2. Diccionarios de datos ===")
    print(f"Registros SDM630: {', '.join(MAPA_SDM630)}")
    print(f"Registros MPPT Phocos: {', '.join(MAPA_MPPT_PHOCOS)}")
    print(f"Registros MPU6050: {', '.join(MAPA_MPU6050)}")

    print("\n=== 3. Modulos optimizados ===")
    filtradas = filtrar_ruido_termico_opt(TEMPERATURAS_CALDERA)
    evaluar_alertas(TEMPERATURAS_CALDERA, filtradas)
    print(f"Angulos de servo procesados: "
          f"{len(procesar_coordenadas_servo())}")


if __name__ == "__main__":
    ejecutar_sistema()
