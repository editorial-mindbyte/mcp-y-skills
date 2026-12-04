"""Prueba el servidor del tiempo sin abrir ninguna IA.

Con tu clave en .env:  uv run --env-file .env probar.py
Sin clave verás el error que recibiría Claude.
"""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        r = await c.call_tool(
            "buscar_municipio", {"nombre": "Valencia"}
        )
        if r.is_error:
            print("Error:", r.content[0].text)
            return
        municipios = r.structured_content["result"]
        print("Municipios:", municipios[:3])

        codigo = municipios[0]["codigo"]
        r = await c.call_tool(
            "prevision", {"codigo": codigo, "dias": 2}
        )
        if r.is_error:
            print("Error:", r.content[0].text)
            return
        for dia in r.structured_content["result"]:
            print(dia)


asyncio.run(main())
