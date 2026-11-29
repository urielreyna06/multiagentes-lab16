## Objetivo
Agregar prioridad (alta, media, baja) al gestor de tareas, con flujo de tres agentes (Planificador, Implementador, Revisor) sobre Ollama local y un requisito leído por MCP. Los agentes solo proponen texto; los cambios los aplicó una persona.

## Requisito extraído por MCP (herramienta de solo lectura `requisito_prioridad`)
> Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError. Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas). Agregar pruebas válidas, inválidas y de regresión.

Salida real de la llamada: [evidencias/05_llamada_mcp.txt](evidencias/05_llamada_mcp.txt)

## Cambios
- `tareas.py`: `agregar(tareas, titulo, prioridad="media")` con validación; nueva `filtrar_por_prioridad`; `pendientes` sin cambios.
- `tests/test_tareas.py`: se conservan las 2 pruebas base y se agregan 6.
- `mcp_requisitos.py`, `multiagentes.py`, `llamada_mcp.py`: orquestador y servidor MCP (transporte en memoria).
- `.github/workflows/ci.yml`: job `test` en PR y push a main; job `delivery` solo tras push a main (empaqueta `tareas.py`, no despliega).
- `.gitignore`, `evidencias/`.

## Evidencias
- Línea base: 2 pruebas OK (`evidencias/04_pruebas_linea_base.txt`)
- Después: 8 pruebas OK (`evidencias/06_pruebas_despues.txt`), diff en `evidencias/07_diff.txt`
- Trazas: `01_plan.md`, `02_propuesta.md`, `03_revision.md` y confrontación humana en `08_confrontacion_revision.md`
- Control de seguridad: `09_control_seguridad.txt`
- Desviaciones respecto a la guía: `00_desviaciones.md`

## Pruebas ejecutadas
`python -m unittest discover -s tests -v` -> 8 pruebas, OK (local, Python 3.13). CI las corre en Python 3.12.

## Riesgos
- La propuesta del Implementador tenía errores (rompía `pendientes`) y no se aplicó tal cual; el código fue escrito a mano.
- El informe del Revisor (LLM) es variable y no es evidencia; la aceptación depende de las pruebas.
- Las prioridades distinguen mayúsculas/minúsculas ("Alta" se rechaza).
- El job `delivery` solo genera un artefacto; no hay despliegue externo.

## Checklist
- [x] Pruebas locales verdes (8/8)
- [x] Las 2 pruebas base se conservan
- [x] MCP de solo lectura, sin credenciales ni datos personales (grep en 09_control_seguridad.txt)
- [x] Repositorio privado
- [x] Alcance revisado con `git diff --check`
- [ ] Check de GitHub Actions en verde (pendiente al abrir el PR)
- [ ] Revisión cruzada de otra persona (no disponible; ver desviaciones)
