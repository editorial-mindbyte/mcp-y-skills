"""Servidor MCP con la previsión del tiempo de AEMET.

Necesita una clave gratuita de AEMET OpenData
(https://opendata.aemet.es). La clave NUNCA va en el
código: se lee de la variable de entorno AEMET_API_KEY.

    uv run mcp install server.py -f .env

(Sin --name: con él, mcp install no lee «dependencies».)

Pruébalo sin Claude:
    uv run --env-file .env probar.py
"""
import json
import os
import unicodedata
from typing import Annotated

import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

API = "https://opendata.aemet.es/opendata/api"

# dependencies: lo que mcp install instala para
# Claude Desktop, además de mcp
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
    """La clave de la variable de entorno o un error."""
    valor = os.environ.get("AEMET_API_KEY", "").strip()
    if not valor:
        raise ToolError(
            "Falta la clave de AEMET. Pídela gratis en "
            "opendata.aemet.es y guárdala en la variable "
            "de entorno AEMET_API_KEY."
        )
    return valor


def leer(respuesta: httpx.Response):
    """JSON en UTF-8 o, si falla, en Latin-1 (AEMET usa
    a veces la codificación antigua)."""
    try:
        texto = respuesta.content.decode("utf-8")
    except UnicodeDecodeError:
        texto = respuesta.content.decode("latin-1")
    return json.loads(texto)


def pedir(ruta: str):
    """AEMET responde en dos pasos: primero un aviso con
    una URL «datos» y luego, en esa URL, los datos."""
    cabeceras = {"api_key": clave()}
    try:
        with httpx.Client(timeout=20) as cliente:
            r = cliente.get(API + ruta, headers=cabeceras)
            if r.status_code == 401 or not r.content:
                raise ToolError(
                    "AEMET no acepta la clave. Revisa que "
                    "la copiaste entera y sin espacios."
                )
            if r.status_code == 429:
                raise ToolError(
                    "AEMET pide que esperes un poco: "
                    "demasiadas consultas seguidas."
                )
            try:
                aviso = leer(r)
            except ValueError:  # no es JSON
                raise ToolError(
                    "AEMET ha respondido algo que no "
                    f"entiendo (código {r.status_code})."
                )
            if aviso.get("estado") != 200:
                motivo = aviso.get("descripcion") or ""
                raise ToolError(
                    "AEMET dice: " + motivo.strip()
                )
            datos = cliente.get(aviso["datos"])
            datos.raise_for_status()
            return leer(datos)
    except httpx.HTTPError as e:
        raise ToolError(f"No puedo hablar con AEMET: {e}")


def normalizar(texto: str) -> str:
    """Sin tildes: «Avila» encuentra «Ávila»."""
    letras = unicodedata.normalize("NFD", texto.lower())
    return "".join(
        c for c in letras if unicodedata.category(c) != "Mn"
    )


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def buscar_municipio(
    nombre: Annotated[
        str,
        Field(min_length=2, description="Municipio"),
    ],
) -> list[Municipio]:
    """Busca el código de un municipio español.

    Hace falta para pedir la previsión.
    """
    buscado = normalizar(nombre)
    encontrados = [
        Municipio(
            codigo=m["id"].removeprefix("id"),
            nombre=m["nombre"],
        )
        for m in pedir("/maestro/municipios")
        if buscado in normalizar(m["nombre"])
    ]
    return encontrados[:10]


def primero(lista: list, campo: str = "value"):
    """El primer valor con dato (AEMET da varios por franjas
    horarias)."""
    for elemento in lista or []:
        valor = elemento.get(campo)
        if valor not in (None, ""):
            return valor
    return None


def maximo(lista: list) -> int | None:
    """El valor más alto de todas las franjas del día."""
    valores = [
        int(e["value"]) for e in lista or []
        if e.get("value") not in (None, "")
    ]
    return max(valores) if valores else None


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def prevision(
    codigo: Annotated[
        str,
        Field(
            pattern=r"^\d{5}$",
            description="Código del municipio: 46250",
        ),
    ],
    dias: Annotated[int, Field(ge=1, le=7)] = 3,
) -> list[Dia]:
    """Previsión de AEMET de un municipio (1 a 7 días).

    prob_lluvia es la probabilidad más alta del día, en %.
    Si no sabes el código, usa antes buscar_municipio.
    """
    ruta = "/prediccion/especifica/municipio/diaria/"
    datos = pedir(ruta + codigo)
    resultado = []
    for dia in datos[0]["prediccion"]["dia"][:dias]:
        temperatura = dia.get("temperatura", {})
        lluvias = dia.get("probPrecipitacion")
        cielos = dia.get("estadoCielo")
        cielo = primero(cielos, "descripcion")
        resultado.append(Dia(
            fecha=dia.get("fecha", "")[:10],
            cielo=cielo or "sin dato",
            temp_maxima=temperatura.get("maxima"),
            temp_minima=temperatura.get("minima"),
            prob_lluvia=maximo(lluvias),
        ))
    return resultado


if __name__ == "__main__":
    mcp.run()
