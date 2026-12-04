"""Tu primer agente: un modelo gratuito en tu ordenador (Ollama) + tu servidor de gastos.

Antes:  instala Ollama (https://ollama.com) y descarga un modelo que admita
herramientas, por ejemplo:   ollama pull qwen3:4b

    uv run agente_ollama.py "¿Cuánto gasté en ocio en noviembre de 2026?"
"""
import asyncio
import os
import sys

import ollama

from conexion import servidor_de_gastos, texto_del_resultado

MODELO = os.environ.get("OLLAMA_MODELO", "qwen3:4b")


async def main(pregunta: str):
    async with servidor_de_gastos() as mcp:
        # 1. Pedimos al servidor sus herramientas y se las describimos al modelo.
        herramientas = [
            {"type": "function", "function": {
                "name": h.name,
                "description": h.description or "",
                "parameters": h.input_schema,
            }}
            for h in (await mcp.list_tools()).tools
        ]
        print("Herramientas:", [h["function"]["name"] for h in herramientas])

        mensajes = [{"role": "user", "content": pregunta}]
        while True:
            # 2. Le pasamos la conversación y las herramientas al modelo.
            respuesta = ollama.chat(model=MODELO, messages=mensajes, tools=herramientas)
            mensajes.append(respuesta.message)

            # 4. Si ya no pide herramientas, tenemos la respuesta.
            if not respuesta.message.tool_calls:
                print("\nRespuesta:", respuesta.message.content)
                return

            # 3. Si pide herramientas, las ejecutamos en el servidor y le damos el resultado.
            for llamada in respuesta.message.tool_calls:
                nombre, datos = llamada.function.name, llamada.function.arguments
                print(f"→ El modelo usa {nombre} con {datos}")
                resultado = await mcp.call_tool(nombre, datos)
                mensajes.append({
                    "role": "tool",
                    "tool_name": nombre,
                    "content": texto_del_resultado(resultado),
                })


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "¿Cuánto gasté en ocio en noviembre de 2026?"))
