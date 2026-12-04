"""Prueba el servidor de gastos sin abrir ninguna app de IA.

Usa una copia de la hoja, así que no toca tus datos.
"""
import asyncio
import os
import shutil
import tempfile
from pathlib import Path

copia = Path(tempfile.mkdtemp()) / "gastos.csv"
shutil.copy(Path(__file__).parent / "gastos.csv", copia)
os.environ["GASTOS_CSV"] = str(copia)

from mcp import Client  # noqa: E402

from server import mcp  # noqa: E402


async def main():
    async with Client(mcp) as c:
        r = await c.call_tool(
            "resumen_mes", {"mes": "2026-11"}
        )
        print("Resumen:", r.structured_content)

        r = await c.call_tool(
            "anotar_gasto",
            {"concepto": "Pan", "categoria": "comida",
             "importe": 2.4, "fecha": "2026-12-03"},
        )
        print("Anotado:", r.structured_content)

        r = await c.call_tool(
            "buscar_gastos",
            {"mes": "2026-12", "categoria": "comida"},
        )
        print("Comida en diciembre:", r.structured_content)

        r = await c.call_tool(
            "resumen_mes", {"mes": "noviembre"}
        )
        print("Error:", r.is_error, r.content[0].text)

        r = await c.call_tool(
            "anotar_gasto",
            {"concepto": "Regalo", "categoria": "regalos",
             "importe": 30},
        )
        print("Error:", r.is_error, r.content[0].text[:120])


asyncio.run(main())
