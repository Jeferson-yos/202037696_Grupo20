
angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo():
    """Convierte los ángulos flotantes a valores enteros."""
    angulos_enteros = []

    for angulo in angulos_eje_robot:
        valor_final = int(angulo)
        angulos_enteros.append(valor_final)

    return angulos_enteros


# Ejecutar el procesamiento
resultado = procesar_coordenadas_servo()
