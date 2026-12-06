"""Servidor de gastos con recursos y prompts (capítulo 9).

Es el servidor de 02-gastos con dos añadidos:
- Recursos: datos que se leen (las categorías y los
  gastos de un mes).
- Un prompt: la plantilla del informe mensual, que eliges
  tú.

Pruébalo sin Claude:   uv run probar.py
"""
import csv
import os
from datetime import date
from pathlib import Path
from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

CARPETA = Path(__file__).parent
ARCHIVO = Path(
    os.environ.get("GASTOS_CSV", CARPETA / "gastos.csv")
)
COLUMNAS = ["fecha", "concepto", "categoria", "importe"]

Categoria = Literal[
    "comida", "transporte", "casa", "ocio", "salud", "otros"
]

mcp = MCPServer("Gastos")


class Gasto(BaseModel):
    fecha: str
    concepto: str
    categoria: Categoria
    importe: float


class Resumen(BaseModel):
    mes: str
    total: float
    por_categoria: dict[str, float]
    num_gastos: int


def leer_gastos() -> list[Gasto]:
    """Lee el CSV. Si no existe, no hay gastos."""
    if not ARCHIVO.exists():
        return []
    with open(ARCHIVO, encoding="utf-8", newline="") as f:
        return [Gasto(**fila) for fila in csv.DictReader(f)]


def comprobar_mes(mes: str) -> None:
    """Da un error claro si el mes no es AAAA-MM."""
    try:
        date.fromisoformat(mes + "-01")
    except ValueError:
        raise ToolError(
            f"El mes «{mes}» no es válido. "
            "Usa el formato AAAA-MM, por ejemplo 2026-11."
        )


@mcp.tool(
    annotations=ToolAnnotations(read_only_hint=True)
)
def buscar_gastos(
    mes: Annotated[
        str | None,
        Field(description="Mes en formato AAAA-MM"),
    ] = None,
    categoria: Categoria | None = None,
) -> list[Gasto]:
    """Busca gastos por mes, por categoría o por las dos.

    Sin filtros, devuelve todos los gastos.
    """
    if mes:
        comprobar_mes(mes)
    return [
        g
        for g in leer_gastos()
        if (not mes or g.fecha.startswith(mes))
        and (not categoria or g.categoria == categoria)
    ]


@mcp.tool(
    annotations=ToolAnnotations(read_only_hint=True)
)
def resumen_mes(
    mes: Annotated[
        str, Field(description="Mes en formato AAAA-MM")
    ],
) -> Resumen:
    """Total del mes y lo gastado en cada categoría."""
    comprobar_mes(mes)
    gastos = [
        g for g in leer_gastos() if g.fecha.startswith(mes)
    ]
    por_categoria: dict[str, float] = {}
    for g in gastos:
        suma = por_categoria.get(g.categoria, 0) + g.importe
        por_categoria[g.categoria] = round(suma, 2)
    return Resumen(
        mes=mes,
        total=round(sum(g.importe for g in gastos), 2),
        por_categoria=por_categoria,
        num_gastos=len(gastos),
    )


@mcp.tool()
def anotar_gasto(
    concepto: str,
    categoria: Categoria,
    importe: Annotated[
        float,
        Field(gt=0, description="En euros, p. ej. 12.50"),
    ],
    fecha: Annotated[
        str | None,
        Field(description="AAAA-MM-DD; si no se da, hoy"),
    ] = None,
) -> Gasto:
    """Anota un gasto nuevo al final de la hoja."""
    fecha = fecha or date.today().isoformat()
    try:
        date.fromisoformat(fecha)
    except ValueError:
        raise ToolError(
            f"La fecha «{fecha}» no es válida. "
            "Usa el formato AAAA-MM-DD."
        )
    gasto = Gasto(
        fecha=fecha,
        concepto=concepto,
        categoria=categoria,
        importe=round(importe, 2),
    )
    nuevo = not ARCHIVO.exists()
    with open(
        ARCHIVO, "a", encoding="utf-8", newline=""
    ) as f:
        escritor = csv.DictWriter(f, fieldnames=COLUMNAS)
        if nuevo:
            escritor.writeheader()
        fila = gasto.model_dump()
        fila["importe"] = f"{gasto.importe:.2f}"  # 12.50
        escritor.writerow(fila)
    return gasto


# ---------- Recursos: datos que se leen ----------

@mcp.resource("gastos://categorias")
def categorias() -> str:
    """Las categorías permitidas en la hoja de gastos."""
    return ", ".join(Categoria.__args__)


@mcp.resource("gastos://mes/{mes}")
def gastos_del_mes(mes: str) -> str:
    """Los gastos de un mes (AAAA-MM), uno por línea."""
    comprobar_mes(mes)
    lineas = [
        f"{g.fecha} · {g.concepto} · {g.categoria}"
        f" · {g.importe:.2f} €"
        for g in leer_gastos()
        if g.fecha.startswith(mes)
    ]
    return "\n".join(lineas) or f"No hay gastos en {mes}."


# ---------- Prompt: una plantilla que eliges tú ----------

@mcp.prompt()
def informe_mensual(
    mes: Annotated[
        str, Field(description="Mes en formato AAAA-MM")
    ],
) -> str:
    """Prepara el informe de gastos de un mes."""
    return (
        f"Hazme un informe de mis gastos de {mes}.\n"
        "1. Usa resumen_mes para el total y el reparto.\n"
        "2. Usa buscar_gastos para ver los más altos.\n"
        "3. Termina con tres consejos para ahorrar.\n"
        "Sé breve: una tabla y unas pocas frases."
    )


if __name__ == "__main__":
    mcp.run()
