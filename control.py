"""Simulación académica de presión; no controla equipos físicos."""


def simular_presion(presion=1.5, cantidad=10):
    """Reproduce las reglas de la Tarea 2 con datos simulados."""
    for lectura in range(cantidad):
        print(f"Lectura {lectura + 1}: {presion:.2f} bar")
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8
    print("Proceso de monitoreo finalizado.")
    return presion
