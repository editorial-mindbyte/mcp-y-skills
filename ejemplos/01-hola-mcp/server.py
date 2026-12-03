"""Tu primer servidor MCP: una herramienta que saluda.

Pruébalo con el Inspector:  uv run mcp dev server.py
"""
from mcp.server import MCPServer

mcp = MCPServer("Hola")


@mcp.tool()
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"¡Hola, {nombre}!"


if __name__ == "__main__":
    mcp.run()  # stdio, para usarlo desde Claude Desktop o VS Code
