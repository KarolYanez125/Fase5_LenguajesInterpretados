# Comparación de estilo PEP 8

| Aspecto | Antes (archivo aportado) | Después (módulo integrado) |
|---|---|---|
| Espacios alrededor del operador | `if lectura_actual>5.0:` | `if lectura_actual > 5.0:` |
| Instrucciones separadas | `copia_memoria = historico_presion_bar.copy();` | `copia_memoria = historial.copy()` |
| Bloques e indentación | `else:print("Presion estable");historico_presion_bar=copia_memoria` | `else:` seguido de `    print("Presion estable")` y retorno separado |
| Longitud de línea | `dato = input(f"Consulta {numero}/{MAX_CONSULTAS} (salir para terminar): ").strip().lower()` | `mensaje = f"Consulta {numero}/{MAX_CONSULTAS} (salir para terminar): "` y `dato = input(mensaje).strip().lower()` |
| Constantes de módulo | `registros_sdm630 = { ... }` | `REGISTROS_SDM630 = { ... }` |

Los primeros tres ejemplos provienen de la transcripción del escenario incluida en el archivo de la Tarea 4. Los demás provienen del archivo de consulta SDM630. La eliminación de la copia de lista en la versión optimizada es una mejora algorítmica, no una regla PEP 8.
