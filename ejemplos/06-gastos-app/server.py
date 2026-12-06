"""Servidor de gastos con un gráfico dentro del chat.

MCP Apps, capítulo 12. La herramienta grafico_mes devuelve
el resumen del mes, como siempre, y además apunta a una
pequeña página (grafico.html) que las apps compatibles,
como Claude, muestran dentro del chat. Las que no lo
admiten reciben el resumen en texto: sirve en todas.

Pruébalo sin Claude:   uv run probar.py
En Claude:             uv run servidor_http.py (y túnel)
"""
import csv
import os
from datetime import date
from pathlib import Path
from typing import Annotated

from mcp.server import MCPServer
from mcp.server.apps import Apps
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

CARPETA = Path(__file__).parent
ARCHIVO = Path(
    os.environ.get("GASTOS_CSV", CARPETA / "gastos.csv")
)
PAGINA = "ui://gastos/grafico.html"

apps = Apps()


class Resumen(BaseModel):
    mes: str
    total: float
    por_categoria: dict[str, float]
    num_gastos: int


@apps.tool(
    resource_uri=PAGINA,
    annotations=ToolAnnotations(read_only_hint=True),
)
def grafico_mes(
    mes: Annotated[
        str, Field(description="Mes en formato AAAA-MM")
    ],
) -> Resumen:
    """Muestra un gráfico de barras con los gastos del mes
    por categoría."""
    try:
        date.fromisoformat(mes + "-01")
    except ValueError:
        raise ToolError(
            f"El mes «{mes}» no es válido. "
            "Usa AAAA-MM, por ejemplo 2026-11."
        )
    with open(ARCHIVO, encoding="utf-8", newline="") as f:
        gastos = [
            g for g in csv.DictReader(f)
            if g["fecha"].startswith(mes)
        ]
    por_categoria: dict[str, float] = {}
    for g in gastos:
        cat = g["categoria"]
        importe = float(g["importe"])
        suma = por_categoria.get(cat, 0) + importe
        por_categoria[cat] = round(suma, 2)
    return Resumen(
        mes=mes,
        total=round(sum(por_categoria.values()), 2),
        por_categoria=por_categoria,
        num_gastos=len(gastos),
    )


apps.add_html_resource(
    PAGINA,
    (CARPETA / "grafico.html").read_text(encoding="utf-8"),
    title="Gráfico de gastos",
)

mcp = MCPServer("Gastos con gráfico", extensions=[apps])

if __name__ == "__main__":
    mcp.run()
