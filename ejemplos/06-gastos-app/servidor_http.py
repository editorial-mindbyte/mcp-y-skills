"""El servidor del gráfico por HTTP, para usarlo en Claude.

Igual que en 01-hola-mcp (capítulo 11):

    uv run servidor_http.py

y en otra terminal, en una sola línea:

    cloudflared tunnel --url http://localhost:8000
        --http-host-header localhost:8000

Añade la dirección, terminada en /mcp, como conector
personalizado. Si cambias grafico.html, reinicia el
servidor, recarga la página de Claude en el navegador (F5)
y abre un chat nuevo: Claude guarda una copia de la página.
Solo con datos de ejemplo: el túnel no tiene contraseña.
"""
from server import mcp

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        json_response=True,    # respuestas JSON, sin SSE
        stateless_http=True,   # peticiones independientes
    )
