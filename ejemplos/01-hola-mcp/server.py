"""Tu primer servidor MCP: saluda y cuenta días.

Pruébalo sin Claude:          uv run probar.py
Pruébalo con el Inspector:    uv run mcp dev server.py
"""
from datetime import date

from mcp.server import MCPServer

mcp = MCPServer("Hola")


@mcp.tool()
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"¡Hola, {nombre}!"


@mcp.tool()
def dias_hasta(fecha: str) -> int:
    """Cuenta los días que faltan hasta una fecha.

    La fecha va en formato AAAA-MM-DD, por ejemplo
    2026-12-25. Si ya ha pasado, el número sale negativo.
    """
    objetivo = date.fromisoformat(fecha)
    return (objetivo - date.today()).days


if __name__ == "__main__":
    mcp.run()  # stdio, para Claude Desktop o VS Code
