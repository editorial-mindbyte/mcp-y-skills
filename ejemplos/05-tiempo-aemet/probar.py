"""Prueba el servidor del tiempo sin abrir ninguna app de IA.

Con la variable AEMET_API_KEY puesta, consulta AEMET de verdad.
Sin ella, verás el error que recibiría Claude.
"""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        r = await c.call_tool("buscar_municipio", {"nombre": "Valencia"})
        if r.is_error:
            print("Error:", r.content[0].text)
            return
        municipios = r.structured_content["result"]
        print("Municipios:", municipios[:3])

        codigo = municipios[0]["codigo"]
        r = await c.call_tool("prevision", {"codigo": codigo, "dias": 2})
        print("Previsión:", r.structured_content or r.content[0].text)


asyncio.run(main())
