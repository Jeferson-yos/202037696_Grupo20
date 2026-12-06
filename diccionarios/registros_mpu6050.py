"""Mapa de registros del sensor inercial MPU6050 (aporte de Estudiante 1).

Integracion Tarea 5 - el archivo original no tenia indentacion ni
extension .py; normalizado bajo PEP 8 por el Auditor PEP 8.
"""

MAPA_MPU6050 = {
    "0x3B": {
        "nombre_registro": "ACCEL_XOUT_H",
        "mascara_bits": 0xFF,
        "frecuencia_muestreo_hz": 1000,
    },
    "0x3D": {
        "nombre_registro": "ACCEL_YOUT_H",
        "mascara_bits": 0xFF,
        "frecuencia_muestreo_hz": 1000,
    },
    "0x6B": {
        "nombre_registro": "PWR_MGMT_1",
        "mascara_bits": 0x40,
        "frecuencia_muestreo_hz": 1000,
    },
}

MAX_CONSULTAS = 10


def mostrar_registros():
    """Imprime todos los registros del mapa."""
    print("\n--- MAPA DE REGISTROS MPU6050 ---")
    for direccion, datos in MAPA_MPU6050.items():
        print(f"\nDireccion: {direccion}")
        print(f"Nombre: {datos['nombre_registro']}")
        print(f"Mascara de bits: {hex(datos['mascara_bits'])}")
        print(f"Frecuencia: {datos['frecuencia_muestreo_hz']} Hz")


def consultar_direccion(direccion):
    """Devuelve el registro de una direccion o None si no existe."""
    return MAPA_MPU6050.get(direccion.strip().upper().replace("0X", "0x"))


def consultar_campo(direccion, campo):
    """Devuelve un campo de un registro o None si no existe."""
    datos = consultar_direccion(direccion)
    return datos.get(campo) if datos is not None else None


def menu():
    """Menu interactivo con un numero limitado de consultas."""
    print("SISTEMA DE CONSULTA DEL SENSOR MPU6050")
    for intento in range(1, MAX_CONSULTAS + 1):
        print(f"\nConsulta {intento} de {MAX_CONSULTAS}")
        print("1. Mostrar todos los registros")
        print("2. Consultar por direccion")
        print("3. Consultar un campo especifico")
        print("4. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            mostrar_registros()
        elif opcion == "2":
            direccion = input("Direccion (0x3B, 0x3D o 0x6B): ")
            datos = consultar_direccion(direccion)
            print(datos if datos is not None
                  else "La direccion no existe en el mapa de registros.")
        elif opcion == "3":
            direccion = input("Direccion del registro: ")
            campo = input("Campo (nombre_registro, mascara_bits, "
                          "frecuencia_muestreo_hz): ").strip()
            valor = consultar_campo(direccion, campo)
            print(f"Resultado: {valor}" if valor is not None
                  else "El campo no existe en ese registro.")
        elif opcion == "4":
            print("Programa finalizado.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")
    print("\nFin de las consultas controladas.")


if __name__ == "__main__":
    menu()
