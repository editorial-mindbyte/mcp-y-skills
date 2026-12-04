"""Lo que comparten los dos agentes: arrancar tu servidor de gastos."""
from pathlib import Path

from mcp import Client, StdioServerParameters

GASTOS = (Path(__file__).parent.parent / "02-gastos").resolve()


def servidor_de_gastos() -> Client:
    """Un cliente MCP que arranca el servidor de 02-gastos, como Claude Desktop."""
    return Client(StdioServerParameters(
        command="uv",
        args=["run", "--directory", str(GASTOS), "server.py"],
    ))


def texto_del_resultado(resultado) -> str:
    """Lo que devolvió la herramienta, en texto (o el error, si falló)."""
    texto = "\n".join(c.text for c in resultado.content if c.type == "text")
    return ("ERROR: " + texto) if resultado.is_error else texto
