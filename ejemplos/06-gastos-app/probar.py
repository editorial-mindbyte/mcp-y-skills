"""Prueba el servidor del gráfico sin abrir ninguna IA."""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        t = await c.list_tools()
        for h in t.tools:
            ui = (h.meta or {}).get("ui")
            print("Herramienta:", h.name, "→ página:", ui)

        r = await c.call_tool(
            "grafico_mes", {"mes": "2026-11"}
        )
        print("Datos:", r.structured_content)
        texto = " ".join(r.content[0].text.split())
        print("Texto para la IA:", texto[:40], "…")

        uri = "ui://gastos/grafico.html"
        p = await c.read_resource(uri)
        pagina = p.contents[0]
        print("Página:", pagina.mime_type,
              len(pagina.text), "caracteres")


asyncio.run(main())
