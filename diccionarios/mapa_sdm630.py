"""Mapa de registros del analizador de redes trifasicas Eastron SDM630.

Tarea 3 - Escenario 4. Autor: Cristhian Camilo Arenas Londono.
Registros Modbus RTU (funcion 04), dos registros de 16 bits por magnitud
en formato IEEE754 de 32 bits.
"""

MAPA_SDM630 = {
    "0x00": {
        "parametro": "Voltaje L1 (fase-neutro)",
        "fase": "L1",
        "formato_dato": "Float32",
        "umbral_alarma": 250.0,
        "unidad": "V",
        "registro_modbus": 30001,
    },
    "0x06": {
        "parametro": "Corriente L1",
        "fase": "L1",
        "formato_dato": "Float32",
        "umbral_alarma": 100.0,
        "unidad": "A",
        "registro_modbus": 30007,
    },
    "0x46": {
        "parametro": "Frecuencia de red",
        "fase": "System",
        "formato_dato": "Float32",
        "umbral_alarma": 52.0,
        "unidad": "Hz",
        "registro_modbus": 30071,
    },
}

ALIAS_REGISTROS = {
    "voltaje": "0x00",
    "corriente": "0x06",
    "frecuencia": "0x46",
}

MAX_INTENTOS = 3  # control numerico del ciclo de busqueda


def normalizar_entrada(texto):
    """Convierte '0x6', '06' o 'corriente' en una clave valida."""
    texto = texto.strip().lower()
    if texto in ALIAS_REGISTROS:
        return ALIAS_REGISTROS[texto]
    try:
        return "0x{:02X}".format(int(texto, 16))
    except ValueError:
        return None


def mostrar_registro(direccion, datos):
    """Imprime la ficha de un registro del SDM630."""
    nombre = datos.get("parametro", "Sin nombre")
    print("\n" + "=" * 46)
    print(f" REGISTRO {direccion} - {nombre}")
    print("=" * 46)
    print(f"  Registro Modbus : {datos.get('registro_modbus', 'N/D')}")
    print(f"  Fase            : {datos.get('fase', 'N/D')}")
    print(f"  Formato de dato : {datos.get('formato_dato', 'N/D')}"
          " (IEEE754)")
    print(f"  Umbral alarma   : {datos.get('umbral_alarma', 'N/D')} "
          f"{datos.get('unidad', '')}")
    print("=" * 46 + "\n")


def main():
    """Consulta interactiva con acceso seguro mediante .get()."""
    print("Consulta de registros - Eastron SDM630")
    print("Direcciones:", ", ".join(MAPA_SDM630),
          "| Nombres:", ", ".join(ALIAS_REGISTROS), "\n")
    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input(f"[Intento {intento}/{MAX_INTENTOS}] "
                        "Direccion o nombre del registro: ")
        clave = normalizar_entrada(entrada)
        registro = MAPA_SDM630.get(clave) if clave else None
        if registro is not None:
            mostrar_registro(clave, registro)
            return
        print(f"  [ERROR] '{entrada}' no existe en el mapa de registros.\n")
    print("Se alcanzo el limite de intentos. Consulta finalizada.")


if __name__ == "__main__":
    main()
