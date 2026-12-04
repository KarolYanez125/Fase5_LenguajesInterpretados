"""Punto de entrada del sistema académico de monitoreo industrial."""

from control import simular_presion
from registros import consultar_registros
from rendimiento import ejecutar_comparacion


def main():
    """Presenta el menú de los tres módulos de simulación."""
    acciones = {
        "1": simular_presion,
        "2": consultar_registros,
        "3": ejecutar_comparacion,
    }
    while True:
        print("\nSISTEMA DE MONITOREO Y CONTROL DE VARIABLES INDUSTRIALES")
        print("1. Simulación de presión de gas natural")
        print("2. Consulta de registros eléctricos SDM630")
        print("3. Monitoreo hidráulico y comparación de CPU")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Sistema finalizado.")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opción inválida. Intente nuevamente.")
        else:
            accion()


if __name__ == "__main__":
    main()
