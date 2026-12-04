"""Tu primer agente con la API de Claude + tu servidor de
gastos.

La API de Claude se paga por uso (no es la suscripción de
claude.ai). Credenciales: inicia sesión con
ant auth login  o pon tu clave en la variable
ANTHROPIC_API_KEY. Nunca escribas la clave en el código.

    uv run agente_claude.py "¿Cuánto gasté en ocio?"

Escribimos el bucle a mano para ver cómo funciona por
dentro. En un proyecto real, el SDK tiene atajos que lo
hacen por ti: el «tool runner» y anthropic.lib.tools.mcp,
que convierte las herramientas MCP directamente.
"""
import asyncio
import os
import sys

import anthropic

from conexion import servidor_de_gastos, texto_del_resultado

MODELO = os.environ.get("CLAUDE_MODELO", "claude-opus-5-5")
PREGUNTA = "¿Cuánto gasté en ocio en noviembre de 2026?"


async def main(pregunta: str):
    claude = anthropic.Anthropic()
    async with servidor_de_gastos() as mcp:
        # 1. Pedimos sus herramientas al servidor y se
        #    las describimos a Claude.
        lista = (await mcp.list_tools()).tools
        herramientas = [
            {
                "name": h.name,
                "description": h.description or "",
                "input_schema": h.input_schema,
            }
            for h in lista
        ]
        print("Herramientas:", [h.name for h in lista])

        mensajes = [{"role": "user", "content": pregunta}]
        while True:
            # 2. Le pasamos la conversación y las
            #    herramientas a Claude.
            respuesta = claude.messages.create(
                model=MODELO,
                max_tokens=16000,
                tools=herramientas,
                messages=mensajes,
            )
            mensajes.append(
                {"role": "assistant",
                 "content": respuesta.content}
            )

            # 4. Si no pide herramientas, ya ha terminado.
            if respuesta.stop_reason != "tool_use":
                if respuesta.stop_reason == "refusal":
                    print("\nClaude no quiere responder.")
                for bloque in respuesta.content:
                    if bloque.type == "text":
                        print("\nRespuesta:", bloque.text)
                return

            # 3. Ejecutamos cada herramienta que pide y le
            #    damos todos los resultados juntos.
            resultados = []
            for bloque in respuesta.content:
                if bloque.type != "tool_use":
                    continue
                print(f"→ Claude usa {bloque.name}"
                      f" con {bloque.input}")
                resultado = await mcp.call_tool(
                    bloque.name, bloque.input
                )
                texto = texto_del_resultado(resultado)
                resultados.append({
                    "type": "tool_result",
                    "tool_use_id": bloque.id,
                    "content": texto,
                    "is_error": resultado.is_error,
                })
            mensajes.append(
                {"role": "user", "content": resultados}
            )


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or PREGUNTA))
