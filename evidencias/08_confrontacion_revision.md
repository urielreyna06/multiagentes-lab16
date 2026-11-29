# Confrontación de 03_revision.md con la evidencia real

Evidencia real: `06_pruebas_despues.txt` (8 pruebas, OK, exit code 0), `07_diff.txt` y `tareas.py`.

| # | Afirmación del revisor | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Se agrega prioridad por defecto "media" | Correcta | `agregar(tareas, titulo, prioridad="media")`; `test_prioridad_por_defecto` OK |
| 2 | Se rechaza cualquier prioridad inválida con ValueError | Correcta | `_validar_prioridad`; `test_prioridad_invalida` y `test_filtro_prioridad_invalida` OK (además `filtrar_por_prioridad` también valida, algo que el revisor no menciona) |
| 3 | Se crea `filtrar_por_prioridad` | Correcta | `test_filtrar_por_prioridad` OK |
| 4 | Hay pruebas válidas, inválidas y de regresión | Correcta | `test_prioridad_valida`, `test_prioridad_invalida`, `test_pendientes_regresion`, más las 2 de base |
| 5 | "El código funciona correctamente sin ningún problema" | Correcta pero sobrerrevisada | Las 8 pruebas pasan, pero el revisor no cita ninguna prueba ni línea; la frase es una conclusión categórica sin evidencia explícita, justo lo que el prompt le pedía evitar |

Omisiones del revisor (no señaló nada de esto):
- No evaluó seguridad (el prompt lo pedía): no hay entrada externa ni E/S, riesgo bajo, pero no lo dijo.
- No señaló faltantes: por ejemplo, `agregar` acepta prioridades solo en minúsculas exactas (no normaliza "Alta"), y no hay prueba de `pendientes` sobre una lista vacía.
- Ninguna afirmación incorrecta detectada; el valor del informe es bajo porque es genérico. La aprobación se basa en las pruebas, no en este texto.

Nota: el informe del revisor se generó con el código ya corregido por el humano; la propuesta del implementador (`02_propuesta.md`) tenía defectos que NO se aplicaron: su `pendientes` filtraba solo prioridad "media" (rompía la API antigua) y su `test_filtro_prioridad` esperaba 2 tareas "media" sobre datos que solo tienen 1.

## Otras ejecuciones del Revisor (variabilidad)
El modo revisar se ejecutó tres veces sobre el mismo código (la 1.ª es `03_revision.md`; la última, tomada durante la captura de pantalla, es `03_revision_ejecucion_captura.md`). El texto cambia en cada ejecución. En una ejecución intermedia (solo visible en la captura intermedia, no guardada) el revisor llegó a inventar una "clase `Tareas`" y "faltantes" sobre almacenamiento y tareas completadas que no están en el requisito MCP: afirmaciones incorrectas. Conclusión: el informe del LLM no es evidencia; lo que decide es el resultado de las pruebas (8 OK, exit code 0).
