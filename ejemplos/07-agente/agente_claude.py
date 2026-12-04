"""Tu primer agente con la API de Claude + tu servidor de gastos.

La API de Claude se paga por uso (no es la suscripción de claude.ai).
Credenciales: inicia sesión con  ant auth login  o pon tu clave en la
variable ANTHROPIC_API_KEY. Nunca escribas la clave en el código.

    uv run agente_claude.py "¿Cuánto gasté en ocio en noviembre de 2026?"

Escribimos el bucle a mano para ver cómo funciona por dentro. En un proyecto
real, el SDK tiene atajos que lo hacen por ti: el «tool runner» y
anthropic.lib.tools.mcp, que convierte las herramientas MCP directamente.
"""
import asyncio
import os
import sys

import anthropic

from conexion import servidor_de_gastos, texto_del_resultado

MODELO = os.environ.get("CLAUDE_MODELO", "claude-opus-5-5")


async def main(pregunta: str):
    claude = anthropic.Anthropic()
    async with servidor_de_gastos() as mcp:
        # 1. Pedimos al servidor sus herramientas y se las describimos a Claude.
        herramientas = [
            {"name": h.name, "description": h.description or "", "input_schema": h.input_schema}
            for h in (await mcp.list_tools()).tools
        ]
        print("Herramientas:", [h["name"] for h in herramientas])

        mensajes = [{"role": "user", "content": pregunta}]
        while True:
            # 2. Le pasamos la conversación y las herramientas a Claude.
            respuesta = claude.messages.create(
                model=MODELO, max_tokens=16000, tools=herramientas, messages=mensajes,
            )
            mensajes.append({"role": "assistant", "content": respuesta.content})

            # 4. Si ya no pide herramientas, tenemos la respuesta.
            if respuesta.stop_reason != "tool_use":
                if respuesta.stop_reason == "refusal":
                    print("\nClaude no ha querido responder a esto.")
                for bloque in respuesta.content:
                    if bloque.type == "text":
                        print("\nRespuesta:", bloque.text)
                return

            # 3. Ejecutamos en el servidor cada herramienta que pide y le damos los resultados
            #    (todos juntos, en un solo mensaje).
            resultados = []
            for bloque in respuesta.content:
                if bloque.type == "tool_use":
                    print(f"→ Claude usa {bloque.name} con {bloque.input}")
                    resultado = await mcp.call_tool(bloque.name, bloque.input)
                    resultados.append({
                        "type": "tool_result",
                        "tool_use_id": bloque.id,
                        "content": texto_del_resultado(resultado),
                        "is_error": resultado.is_error,
                    })
            mensajes.append({"role": "user", "content": resultados})


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "¿Cuánto gasté en ocio en noviembre de 2026?"))
