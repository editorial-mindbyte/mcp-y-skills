"""Prueba el servidor sin abrir ninguna app de IA."""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as cliente:
        lista = await cliente.list_tools()
        for herramienta in lista.tools:
            print("-", herramienta.name)

        r = await cliente.call_tool(
            "saludar", {"nombre": "Ana"}
        )
        print(r.content[0].text)

        r = await cliente.call_tool(
            "dias_hasta", {"fecha": "2026-12-25"}
        )
        print("Días hasta Navidad:", r.content[0].text)


asyncio.run(main())
