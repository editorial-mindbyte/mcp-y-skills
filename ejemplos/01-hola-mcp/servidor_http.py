"""El servidor Hola por HTTP en vez de stdio.

Mismas herramientas, otra forma de arrancar. Queda en
http://127.0.0.1:8000/mcp

    uv run servidor_http.py

Para usarlo desde Claude en el navegador, en otra terminal
ábrele un túnel rápido de Cloudflare:

    cloudflared tunnel --url http://localhost:8000
        --http-host-header localhost:8000

(todo en una línea) y añade la dirección que te da,
terminada en /mcp, como conector personalizado.

--http-host-header: el servidor solo acepta peticiones
dirigidas a localhost (protección contra el «DNS
rebinding»); sin esa opción responde 421.
Los túneles rápidos no admiten SSE: respondemos en JSON.
El túnel es solo para probar: ciérralo (Ctrl+C) al acabar.
"""
from server import mcp

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        json_response=True,    # respuestas JSON, sin SSE
        stateless_http=True,   # peticiones independientes
    )
