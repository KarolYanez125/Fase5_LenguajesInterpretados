"""Comparación de CPU y equivalencia funcional de presión hidráulica."""

from contextlib import redirect_stdout
from io import StringIO
from statistics import median
from time import process_time_ns

LECTURAS_INICIALES = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
LECTURAS_PRUEBA = [4.8, 5.0, 5.2, 5.8, 4.7] * 200
REPETICIONES = 7


def verificar_original(lectura_actual, historial):
    """Versión de referencia que copia la lista en cada lectura."""
    copia_memoria = historial.copy()
    copia_memoria.append(lectura_actual)
    if lectura_actual > 5.0:
        print("Presion alta")
    else:
        print("Presion estable")
    return copia_memoria


def verificar_optimizada(lectura_actual, historial):
    """Actualiza el historial sin copiarlo en cada lectura."""
    historial.append(lectura_actual)
    if lectura_actual > 5.0:
        print("Presion alta")
    else:
        print("Presion estable")
    return historial


def probar_funcion(funcion, lecturas=None):
    """Ejecuta una función y recupera historial y mensajes."""
    if lecturas is None:
        lecturas = [4.8, 5.0, 5.2, 5.8, 4.7]
    historial = LECTURAS_INICIALES.copy()
    salida = StringIO()
    with redirect_stdout(salida):
        for lectura in lecturas:
            historial = funcion(lectura, historial)
    return historial, salida.getvalue()


def validar_funciones():
    """Comprueba la equivalencia funcional, incluido el límite de 5 bar."""
    original = probar_funcion(verificar_original)
    optimizado = probar_funcion(verificar_optimizada)
    esperado = [
        "Presion estable", "Presion estable", "Presion alta",
        "Presion alta", "Presion estable",
    ]
    assert original == optimizado
    assert optimizado[1].splitlines() == esperado
    assert probar_funcion(verificar_original, LECTURAS_PRUEBA) == (
        probar_funcion(verificar_optimizada, LECTURAS_PRUEBA)
    )
    return optimizado[1]


def medir_cpu(funcion):
    """Mide siete veces el tiempo de CPU para mil lecturas."""
    duraciones_ms = []
    for _ in range(REPETICIONES):
        historial = LECTURAS_INICIALES.copy()
        salida = StringIO()
        with redirect_stdout(salida):
            inicio_ns = process_time_ns()
            for lectura in LECTURAS_PRUEBA:
                historial = funcion(lectura, historial)
            fin_ns = process_time_ns()
        duraciones_ms.append((fin_ns - inicio_ns) / 1_000_000)
    return duraciones_ms


def ejecutar_comparacion():
    """Valida los resultados y presenta el rendimiento medido."""
    print("Historial inicial:", len(LECTURAS_INICIALES))
    print("Lecturas de prueba:", len(LECTURAS_PRUEBA))
    mensajes = validar_funciones()
    print("VALIDACIÓN FUNCIONAL: CORRECTA")
    print(mensajes)
    tiempos_original = medir_cpu(verificar_original)
    tiempos_optimizados = medir_cpu(verificar_optimizada)
    t_original = median(tiempos_original)
    t_optimizado = median(tiempos_optimizados)
    reduccion = (1 - t_optimizado / t_original) * 100
    aceleracion = t_original / t_optimizado
    print("RESULTADOS DE RENDIMIENTO (CPU del proceso)")
    print(f"Original:    {t_original:.4f} ms / 1000 lecturas")
    print(f"Optimizado:  {t_optimizado:.4f} ms / 1000 lecturas")
    print(f"Reducción:   {reduccion:.2f} %")
    print(f"Aceleración: {aceleracion:.2f} veces")
    print("Mediciones originales:", [round(x, 4) for x in tiempos_original])
    print("Mediciones optimizadas:",
          [round(x, 4) for x in tiempos_optimizados])


if __name__ == "__main__":
    ejecutar_comparacion()
