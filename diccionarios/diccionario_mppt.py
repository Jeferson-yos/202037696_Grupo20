"""Mapa de registros del controlador solar MPPT Phocos.

Integracion Tarea 5 - normalizado bajo PEP 8 por el Auditor PEP 8.
"""

MAPA_MPPT_PHOCOS = {
    "0x10": {
        "fuente_hardware": "PV_ARRAY",
        "valor_maximo_seguro": 150.0,
        "bandera_sistema": True,
    },
    "0x11": {
        "fuente_hardware": "BATTERY",
        "valor_maximo_seguro": 60.0,
        "bandera_sistema": True,
    },
    "0x15": {
        "fuente_hardware": "LOAD_RELAY",
        "valor_maximo_seguro": 20.0,
        "bandera_sistema": False,
    },
}


def consultar_registro(direccion):
    """Devuelve el registro solicitado o None si no existe."""
    return MAPA_MPPT_PHOCOS.get(direccion)


if __name__ == "__main__":
    for clave, datos in MAPA_MPPT_PHOCOS.items():
        print(clave, datos["fuente_hardware"], datos["valor_maximo_seguro"])
