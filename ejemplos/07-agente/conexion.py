"""Lo que comparten los dos agentes: el servidor."""
from pathlib import Path

from mcp import Client, StdioServerParameters

AQUI = Path(__file__).parent
GASTOS = (AQUI.parent / "02-gastos").resolve()


def servidor_de_gastos() -> Client:
    """Un cliente MCP que arranca el servidor de 02-gastos,
    igual que lo haría Claude Desktop."""
    return Client(
        StdioServerParameters(
            command="uv",
            args=["run", "--directory", str(GASTOS),
                  "server.py"],
        )
    )


def texto_del_resultado(resultado) -> str:
    """Lo que devolvió la herramienta, en texto
    (o el error, si falló)."""
    texto = "\n".join(
        c.text
        for c in resultado.content
        if c.type == "text"
    )
    if resultado.is_error:
        return "ERROR: " + texto
    return texto
