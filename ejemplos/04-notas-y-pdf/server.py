"""Servidor MCP para buscar en tus notas y PDF (clase 16).

Lee una carpeta con archivos .txt, .md y .pdf. Por defecto,
la carpeta «documentos» de este ejemplo; para usar la tuya,
la variable de entorno NOTAS_DIR.

Pruébalo sin Claude:   uv run probar.py
"""
import os
from pathlib import Path
from typing import Annotated

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import ToolAnnotations
from pydantic import BaseModel, Field
from pypdf import PdfReader

CARPETA = Path(
    os.environ.get(
        "NOTAS_DIR", Path(__file__).parent / "documentos"
    )
).resolve()
TIPOS = {".txt", ".md", ".pdf"}
MAX_CARACTERES = 6000  # nunca un libro entero de golpe

# dependencies: lo que mcp install instala para Claude
# Desktop, además de mcp
mcp = MCPServer("Notas", dependencies=["pypdf==7.2.0"])


class Coincidencia(BaseModel):
    archivo: str
    pagina: int
    fragmento: str


def documentos() -> list[Path]:
    """Los archivos admitidos de la carpeta y subcarpetas."""
    if not CARPETA.is_dir():
        raise ToolError(
            f"No encuentro la carpeta {CARPETA}. "
            "Revisa la variable NOTAS_DIR."
        )
    return sorted(
        p
        for p in CARPETA.rglob("*")
        if p.suffix.lower() in TIPOS
    )


def paginas(archivo: Path) -> list[str]:
    """El texto de cada página (un .txt o .md es una)."""
    if archivo.suffix.lower() == ".pdf":
        return [
            p.extract_text() or ""
            for p in PdfReader(archivo).pages
        ]
    return [
        archivo.read_text(encoding="utf-8", errors="replace")
    ]


def dentro_de_la_carpeta(nombre: str) -> Path:
    """La ruta del archivo, sin dejar salir de la carpeta."""
    ruta = (CARPETA / nombre).resolve()
    if not ruta.is_relative_to(CARPETA):
        raise ToolError(
            "Solo puedo leer archivos de la carpeta de notas."
        )
    if not ruta.is_file() or ruta.suffix.lower() not in TIPOS:
        raise ToolError(
            f"No encuentro «{nombre}». Usa "
            "buscar_en_documentos para ver los nombres."
        )
    return ruta


@mcp.tool(
    annotations=ToolAnnotations(read_only_hint=True)
)
def buscar_en_documentos(
    texto: Annotated[
        str,
        Field(
            min_length=2,
            description="Palabra o frase a buscar",
        ),
    ],
) -> list[Coincidencia]:
    """Busca un texto en tus notas y PDF.

    Devuelve el archivo, la página y un trocito alrededor
    de cada coincidencia (como mucho, 10). Para leer más,
    usa leer_documento.
    """
    buscado = texto.lower()
    resultado = []
    for archivo in documentos():
        for n, pag in enumerate(paginas(archivo), start=1):
            pos = pag.lower().find(buscado)
            if pos < 0:
                continue
            trozo = pag[max(0, pos - 150) : pos + 250]
            resultado.append(
                Coincidencia(
                    archivo=archivo.relative_to(
                        CARPETA
                    ).as_posix(),
                    pagina=n,
                    fragmento=" ".join(trozo.split()),
                )
            )
            if len(resultado) == 10:
                return resultado
    return resultado


@mcp.tool(
    annotations=ToolAnnotations(read_only_hint=True)
)
def leer_documento(
    nombre: Annotated[
        str,
        Field(description="Nombre del archivo, p. ej. a.pdf"),
    ],
    pagina: Annotated[
        int | None,
        Field(ge=1, description="Página; si no, todas"),
    ] = None,
) -> str:
    """Lee el texto de un documento (o de una página)."""
    todas = paginas(dentro_de_la_carpeta(nombre))
    if pagina is not None:
        if pagina > len(todas):
            raise ToolError(
                f"«{nombre}» solo tiene {len(todas)} páginas."
            )
        texto = todas[pagina - 1]
    else:
        texto = "\n\n".join(
            f"[Página {n}]\n{t}"
            for n, t in enumerate(todas, start=1)
        )
    if len(texto) > MAX_CARACTERES:
        texto = (
            texto[:MAX_CARACTERES]
            + "\n\n[Recortado: pide una página concreta.]"
        )
    return texto


if __name__ == "__main__":
    mcp.run()
