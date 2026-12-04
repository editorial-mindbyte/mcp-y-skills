"""Tu primer agente: un modelo gratuito en tu ordenador
(Ollama) + tu servidor de gastos.

Antes: instala Ollama (https://ollama.com) y descarga un
modelo que admita herramientas, por ejemplo:

    ollama pull qwen3:4b
    uv run agente_ollama.py "¿Cuánto gasté en ocio?"
"""
import asyncio
import os
import sys

import ollama

from conexion import servidor_de_gastos, texto_del_resultado

MODELO = os.environ.get("OLLAMA_MODELO", "qwen3:4b")
PREGUNTA = "¿Cuánto gasté en ocio en noviembre de 2026?"


async def main(pregunta: str):
    async with servidor_de_gastos() as mcp:
        # 1. Pedimos sus herramientas al servidor y se
        #    las describimos al modelo.
        lista = (await mcp.list_tools()).tools
        herramientas = [
            {
                "type": "function",
                "function": {
                    "name": h.name,
                    "description": h.description or "",
                    "parameters": h.input_schema,
                },
            }
            for h in lista
        ]
        print("Herramientas:", [h.name for h in lista])

        mensajes = [{"role": "user", "content": pregunta}]
        while True:
            # 2. Le pasamos la conversación y las
            #    herramientas al modelo.
            respuesta = ollama.chat(
                model=MODELO,
                messages=mensajes,
                tools=herramientas,
            )
            mensaje = respuesta.message
            mensajes.append(mensaje)

            # 4. Si no pide herramientas, ya ha terminado.
            if not mensaje.tool_calls:
                print("\nRespuesta:", mensaje.content)
                return

            # 3. Si las pide, las ejecutamos en el
            #    servidor y le damos los resultados.
            for llamada in mensaje.tool_calls:
                nombre = llamada.function.name
                datos = llamada.function.arguments
                print(f"→ El modelo usa {nombre}: {datos}")
                res = await mcp.call_tool(nombre, datos)
                mensajes.append({
                    "role": "tool",
                    "tool_name": nombre,
                    "content": texto_del_resultado(res),
                })


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or PREGUNTA))
