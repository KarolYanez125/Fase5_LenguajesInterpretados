"""Consulta de registros didácticos del SDM630, sin conexión física."""

REGISTROS_SDM630 = {
    "0x00": {
        "phase": "L1", "data_format": "Float32", "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1", "data_format": "Float32", "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System", "data_format": "Float32", "alarm_threshold": 52
    },
}
NOMBRES = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46",
}
MAX_CONSULTAS = 3


def buscar_registro(dato):
    """Busca por dirección o nombre y devuelve el registro didáctico."""
    dato = dato.strip().lower()
    direccion = NOMBRES.get(dato, dato)
    return direccion, REGISTROS_SDM630.get(direccion)


def consultar_registros():
    """Permite hasta tres consultas interactivas."""
    print("CONSULTA DE REGISTROS SDM630")
    print("Escriba una dirección (0x00, 0x06, 0x46) o un nombre.")
    for numero in range(1, MAX_CONSULTAS + 1):
        mensaje = f"Consulta {numero}/{MAX_CONSULTAS} (salir para terminar): "
        dato = input(mensaje).strip().lower()
        if dato == "salir":
            print("Consulta finalizada por el usuario.")
            break
        direccion, registro = buscar_registro(dato)
        if registro is None:
            print("No existe el registro. Verifique la dirección o el nombre.")
            continue
        print(f"Dirección: {direccion}")
        print(f"Fase o sistema: {registro['phase']}")
        print(f"Formato de dato: {registro['data_format']}")
        print(f"Umbral didáctico: {registro['alarm_threshold']}\n")
    else:
        print("Se alcanzó el límite permitido de consultas.")
