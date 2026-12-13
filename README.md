# MCP y Skills

Material de trabajo para aprender a **conectar la IA a tus herramientas con MCP** (Model Context Protocol) y a
**enseñarle tus tareas con Skills**: servidores de ejemplo en Python, skills listas para probar y plantillas.

## Qué necesitas
- **Python 3.10 o superior** y **[uv](https://docs.astral.sh/uv/)**, para instalar y ejecutar los ejemplos.
- **Node.js**, para el MCP Inspector y para los servidores que se arrancan con `npx`, como Filesystem (capítulo 3).
- Un cliente compatible con MCP, por ejemplo Claude Desktop o VS Code.

## Cómo usar los ejemplos
Cada carpeta de `ejemplos/` es independiente:

```bash
cd ejemplos/01-hola-mcp
uv sync                     # instala las dependencias con las versiones fijadas
uv run probar.py            # lo prueba sin abrir ninguna app de IA
uv run mcp dev server.py    # abre el servidor en el MCP Inspector
```

## Contenido
| Carpeta | Qué hay |
|---|---|
| `ejemplos/00-carpeta-de-prueba` | Archivos de prueba para el servidor Filesystem (capítulo 3) |
| `ejemplos/00-correos-de-prueba` | Correos de prueba para los conectores de Google (capítulo 4) |
| `ejemplos/00-documento-trampa` | Un presupuesto con una inyección de instrucciones oculta, para probarla sin riesgo (capítulo 17) |
| `ejemplos/01-hola-mcp` | Tu primer servidor: saluda y cuenta días (capítulo 7); por HTTP y por internet (capítulo 11) |
| `ejemplos/02-gastos` | Tu hoja de gastos en CSV: buscar, resumir y anotar (capítulo 8) |
| `ejemplos/03-recursos-y-prompts` | El servidor de gastos con recursos y un prompt de informe mensual (capítulo 9) |
| `ejemplos/04-notas-y-pdf` | Busca y lee en tus notas y PDF (con pypdf), sin salir de la carpeta (capítulo 9) |
| `ejemplos/05-tiempo-aemet` | Previsión de AEMET con la clave en una variable de entorno (capítulo 10) |
| `ejemplos/06-gastos-app` | Un gráfico de tus gastos dentro del chat (MCP Apps, capítulo 12); `servidor_http.py` para probarlo en Claude |
| `ejemplos/07-agente` | Tu primer agente en Python: con Ollama (gratis) o con la API de Claude (capítulo 18) |
| `skills/` | Skills de ejemplo: actas, facturas e informe de gastos, capítulos 13 a 16 (ver [skills/README.md](skills/README.md)) |

## Versiones
Los ejemplos usan el SDK oficial de Python `mcp` 2.x (especificación MCP 2026-07-28). Si vienes de un tutorial
antiguo: `FastMCP` ahora se llama `MCPServer` (`from mcp.server import MCPServer`). Los cambios importantes se
anotan en [NOVEDADES.md](NOVEDADES.md).

## Licencia
El código se publica con licencia MIT (ver [LICENSE](LICENSE)).
