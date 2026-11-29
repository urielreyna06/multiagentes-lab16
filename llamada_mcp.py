import asyncio
from multiagentes import leer_requisito

print("Tool: requisito_prioridad (cliente MCP en memoria)")
print(asyncio.run(leer_requisito()))
