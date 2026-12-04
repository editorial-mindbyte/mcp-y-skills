"""Servidor MCP con la previsión del tiempo de AEMET (clase 17).

Necesita una clave gratuita de AEMET OpenData (https://opendata.aemet.es).
La clave NUNCA va en el código: se lee de la variable AEMET_API_KEY.

    uv run mcp install server.py --name Tiempo -v AEMET_API_KEY=tu_clave

Pruébalo sin Claude:   uv run probar.py   (con la variable puesta)
"""
import json
import os
import unicodedata
from typing import Annotated

import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import ToolAnnotations
from pydantic import BaseModel, Field

API = "https://opendata.aemet.es/opendata/api"

# dependencies: lo que mcp install tiene que instalar para Claude Desktop, además de mcp
mcp = MCPServer("Tiempo", dependencies=["httpx==0.29.0"])


class Municipio(BaseModel):
    codigo: str
    nombre: str


class Dia(BaseModel):
    fecha: str
    cielo: str
    temp_maxima: int | None
    temp_minima: int | None
    prob_lluvia: int | None


def clave() -> str:
    """La clave de la variable de entorno, o un error que se entiende."""
    valor = os.environ.get("AEMET_API_KEY", "").strip()
    if not valor:
        raise ToolError(
            "Falta la clave de AEMET. Pídela gratis en opendata.aemet.es "
            "y guárdala en la variable de entorno AEMET_API_KEY."
        )
    return valor


def pedir(ruta: str):
    """AEMET responde en dos pasos: primero una URL «datos», luego los datos."""
    try:
        with httpx.Client(timeout=20) as cliente:
            r = cliente.get(API + ruta, headers={"api_key": clave()})
            if r.status_code == 401 or not r.content:
                raise ToolError(
                    "AEMET no acepta la clave. Revisa que la copiaste entera "
                    "y que la activaste desde el correo."
                )
            r.raise_for_status()
            aviso = r.json()
            if aviso.get("estado") != 200:
                raise ToolError(f"AEMET dice: {aviso.get('descripcion')}")
            datos = cliente.get(aviso["datos"])
            datos.raise_for_status()
            # AEMET a veces sirve los datos en Latin-1 en vez de UTF-8.
            try:
                texto = datos.content.decode("utf-8")
            except UnicodeDecodeError:
                texto = datos.content.decode("latin-1")
            return json.loads(texto)
    except httpx.HTTPError as e:
        raise ToolError(f"No he podido hablar con AEMET: {e}")


def normalizar(texto: str) -> str:
    """Minúsculas y sin tildes, para que «Avila» encuentre «Ávila»."""
    sin_tildes = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in sin_tildes if unicodedata.category(c) != "Mn")


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def buscar_municipio(
    nombre: Annotated[str, Field(min_length=2, description="Nombre del municipio")],
) -> list[Municipio]:
    """Busca el código de un municipio español (hace falta para la previsión)."""
    buscado = normalizar(nombre)
    encontrados = [
        Municipio(codigo=m["id"].removeprefix("id"), nombre=m["nombre"])
        for m in pedir("/maestro/municipios")
        if buscado in normalizar(m["nombre"])
    ]
    return encontrados[:10]


def primero(lista: list, campo: str = "value"):
    """El primer valor con dato (AEMET da varios por franjas horarias)."""
    for elemento in lista or []:
        valor = elemento.get(campo)
        if valor not in (None, ""):
            return valor
    return None


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def prevision(
    codigo: Annotated[
        str,
        Field(pattern=r"^\d{5}$", description="Código del municipio, p. ej. 46250"),
    ],
    dias: Annotated[int, Field(ge=1, le=7)] = 3,
) -> list[Dia]:
    """Previsión diaria de AEMET para un municipio (de 1 a 7 días).

    Si no sabes el código, usa antes buscar_municipio.
    """
    datos = pedir(f"/prediccion/especifica/municipio/diaria/{codigo}")
    resultado = []
    for dia in datos[0]["prediccion"]["dia"][:dias]:
        temperatura = dia.get("temperatura", {})
        resultado.append(Dia(
            fecha=dia.get("fecha", "")[:10],
            cielo=primero(dia.get("estadoCielo"), "descripcion") or "sin dato",
            temp_maxima=temperatura.get("maxima"),
            temp_minima=temperatura.get("minima"),
            prob_lluvia=primero(dia.get("probPrecipitacion")),
        ))
    return resultado


if __name__ == "__main__":
    mcp.run()
