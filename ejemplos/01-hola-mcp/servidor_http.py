"""El servidor Hola, pero por HTTP en vez de stdio (clase 18).

Mismas herramientas, otra forma de arrancar. Queda en http://127.0.0.1:8000/mcp

    uv run servidor_http.py

Para usarlo desde Claude en el navegador, ábrele un túnel rápido de Cloudflare:

    cloudflared tunnel --url http://localhost:8000

y añade la dirección que te da (terminada en /mcp) como conector personalizado.
Los túneles rápidos no admiten SSE: por eso respondemos en JSON.
El túnel es solo para probar: ciérralo (Ctrl+C) al terminar.
"""
from server import mcp

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        json_response=True,    # respuestas JSON, sin SSE
        stateless_http=True,   # cada petición, independiente
    )
