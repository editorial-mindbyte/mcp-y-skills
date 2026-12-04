"""Prueba el servidor de notas sin abrir ninguna app de IA."""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        r = await c.call_tool("buscar_en_documentos", {"texto": "garantía"})
        for m in r.structured_content["result"]:
            print(f"- {m['archivo']} (pág. {m['pagina']}): {m['fragmento'][:90]}…")

        r = await c.call_tool(
            "leer_documento", {"nombre": "manual-lavadora.pdf", "pagina": 2}
        )
        print("\nPágina 2 del manual:\n" + r.content[0].text[:400])

        r = await c.call_tool("leer_documento", {"nombre": "../server.py"})
        print("\nError:", r.is_error, r.content[0].text)


asyncio.run(main())
