"""Prueba el servidor Hola por HTTP (en local o por túnel).

En una terminal:   uv run servidor_http.py
En otra:           uv run probar_http.py
Por el túnel:      uv run probar_http.py https://….com/mcp
"""
import asyncio
import sys

from mcp import Client

URL = "http://127.0.0.1:8000/mcp"


async def main(url: str):
    async with Client(url) as c:
        herramientas = await c.list_tools()
        nombres = [h.name for h in herramientas.tools]
        print("Herramientas:", nombres)
        r = await c.call_tool("saludar", {"nombre": "Ana"})
        print("Respuesta:", r.content[0].text)


asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else URL))
