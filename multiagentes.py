import asyncio
import subprocess
import sys
from pathlib import Path

from mcp import Client
from mcp.types import TextContent
from mcp_requisitos import mcp
from ollama import chat

MODELO = "qwen2.5-coder:3b"
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)

async def leer_requisito():
    async with Client(mcp) as cliente:
        resultado = await cliente.call_tool(
            "requisito_prioridad", {}
        )
        if resultado.is_error:
            raise RuntimeError("Falló la herramienta MCP")
        return "\n".join(
            x.text for x in resultado.content
            if isinstance(x, TextContent)
        )

def consultar(rol, instruccion, datos):
    respuesta = chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": instruccion},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""

async def proponer():
    req = await leer_requisito()
    base = Path("tareas.py").read_text(encoding="utf-8")
    plan = consultar(
        "planificador",
        "Eres planificador. Define pasos, criterios y pruebas. "
        "No escribas código ni inventes requisitos. "
        "Responde en español, en máximo 40 líneas, con exactamente "
        "estas secciones: 1) Contrato de API (firmas de agregar con "
        "el nuevo parametro prioridad, pendientes y "
        "filtrar_por_prioridad); 2) Prioridades "
        "permitidas; 3) Valor por defecto; 4) Rechazo de valores "
        "inválidos (una prioridad distinta de alta, media o baja "
        "lanza ValueError); 5) Pruebas a crear (lista de nombres "
        "y qué verifica cada una: prioridad por defecto, prioridad "
        "inválida, filtro y regresión de la API antigua). "
        "Usa solo el REQUISITO MCP: no inventes estados, borrado ni "
        "edición. No incluyas bloques de código.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")
    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón tareas.py y tests completos. "
        "Conserva API antigua; no uses paquetes externos.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan
        + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(
        propuesta, encoding="utf-8"
    )
    print("Revise 01_plan.md y 02_propuesta.md.")

async def revisar():
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover",
         "-s", "tests", "-v"],
        capture_output=True, text=True, timeout=30,
    )
    evidencia = ("REQUISITO:\n" + req
        + "\nCÓDIGO:\n" + Path("tareas.py").read_text()
        + "\nTESTS:\n" + Path("tests/test_tareas.py").read_text()
        + "\nRESULTADO:\n" + pruebas.stdout + pruebas.stderr)
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes; "
        "no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(
        informe, encoding="utf-8"
    )
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")

def documentar():
    plan = (EVID / "01_plan.md").read_text(encoding="utf-8")
    codigo = Path("tareas.py").read_text(encoding="utf-8")
    readme = consultar(
        "documentador",
        "Eres documentador. Propón un README.md en español para "
        "este proyecto usando solo el plan y el código recibidos. "
        "No inventes funciones ni comandos que no aparezcan.",
        "PLAN:\n" + plan + "\nCÓDIGO APROBADO:\n" + codigo,
    )
    (EVID / "04_documentador_readme.md").write_text(
        readme, encoding="utf-8"
    )
    print("Revise evidencias/04_documentador_readme.md; "
          "no se escribió README.md.")

if __name__ == "__main__":
    modo = input("Modo (proponer/revisar/documentar): ").strip()
    if modo == "documentar":
        documentar()
    else:
        asyncio.run(revisar() if modo == "revisar" else proponer())
