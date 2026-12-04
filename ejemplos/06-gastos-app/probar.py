"""Prueba el servidor del gráfico sin abrir ninguna app de IA."""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        t = await c.list_tools()
        for h in t.tools:
            print("Herramienta:", h.name, "→ página:", (h.meta or {}).get("ui"))

        r = await c.call_tool("grafico_mes", {"mes": "2026-11"})
        print("Datos para el gráfico:", r.structured_content)

        p = await c.read_resource("ui://gastos/grafico.html")
        print("Página:", p.contents[0].mime_type, len(p.contents[0].text), "caracteres")


asyncio.run(main())
