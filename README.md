# Sistema de monitoreo y control de variables industriales

Proyecto académico del curso Lenguajes Interpretados (202037696). Integra tres ejercicios independientes mediante un menú común. No se conecta a equipos ni implementa un sistema de seguridad industrial. Los umbrales son didácticos, no especificaciones de operación real.

## Ejecución

Requiere Python 3, sin dependencias externas. Desde la carpeta del proyecto:

```bash
python main.py
```

El menú permite simular presión de gas, consultar registros SDM630 y validar y medir el algoritmo de presión hidráulica.

```bash
python rendimiento.py
python -m unittest -v
```

## Estructura

- `main.py`: menú de acceso a los tres módulos.
- `control.py`: simulación de presión de gas (Tarea 2).
- `registros.py`: diccionario y búsqueda SDM630 (Tarea 3).
- `rendimiento.py`: comparación entre copia de lista y actualización directa (Tarea 4).
- `test_sistema.py`: pruebas automatizadas.
- `originales/`: copias textuales de los archivos recibidos para trazabilidad.
- `auditoria_pep8.md`: fragmentos originales y correcciones.
- `resultados_cpu.txt`: mediciones de una ejecución de comprobación, no de la sesión anterior en Colab.

## Metodología de medición

15.000 lecturas iniciales, 1.000 lecturas de prueba, siete repeticiones por versión y mediana del tiempo de CPU, mediante `process_time_ns()`. Se captura la salida en memoria en ambas versiones y se valida el historial y los mensajes. El algoritmo mantiene un umbral único de 5 bar; no representa histéresis real. Las mediciones dependen del entorno de ejecución.
