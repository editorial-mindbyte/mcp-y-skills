"""Prueba los recursos y el prompt sin abrir una IA."""
import asyncio

from mcp import Client

from server import mcp


async def main():
    async with Client(mcp) as c:
        r = await c.list_resources()
        print("Recursos:",
              [str(x.uri) for x in r.resources])

        t = await c.list_resource_templates()
        plantillas = t.resource_templates
        print("Plantillas:",
              [x.uri_template for x in plantillas])

        r = await c.read_resource("gastos://categorias")
        print("Categorías:", r.contents[0].text)

        r = await c.read_resource("gastos://mes/2026-11")
        print("Noviembre:\n" + r.contents[0].text)

        p = await c.list_prompts()
        print("Prompts:", [x.name for x in p.prompts])

        g = await c.get_prompt(
            "informe_mensual", {"mes": "2026-11"}
        )
        print("Plantilla:\n" + g.messages[0].content.text)


asyncio.run(main())
