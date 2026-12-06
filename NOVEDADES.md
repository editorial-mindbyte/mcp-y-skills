# Novedades

Cambios en MCP, en las Skills o en las apps que afectan a los ejemplos.

## Diciembre de 2026
- Primera versión del repositorio. SDK `mcp` 2.3.0 y especificación MCP 2026-07-28.

## Estado de cada aplicación y plan (anexo B del libro)
Versión actualizable del anexo B. Última revisión: 6 de diciembre de 2026.

Aquí va lo que cambia rápido: dónde está cada botón, qué plan incluye qué y qué versiones usa el libro. Todo está comprobado **a fecha de diciembre de 2026**, la mayoría con mis propias cuentas al ensayar los capítulos. Si algo cambia, lo corrijo aquí.

> **Importante:**
> Antes de pagar un plan, comprueba en la página oficial qué incluye. Los precios no van en este anexo a propósito (salvo el mínimo de la API): cambian más que los menús.

### Versiones que usa el libro

| Pieza | Versión | Notas |
|---|---|---|
| Especificación de MCP | 2026-07-28 | La quinta; sin estado |
| SDK de Python (`mcp`) | 2.3.0 | Python 3.10 o superior |
| `anthropic` (cap. 18) | 2.17.0 | Solo para el agente con la API |
| `ollama` (cap. 18) | 0.6.5 | Modelo `qwen3:4b` |
| `pypdf` (cap. 9) | 7.2.0 | Para leer tus PDF |
| `httpx` (cap. 10) | 0.29.0 | Para hablar con AEMET |
| Inspector (cap. 7) | 2.18 | Vía `npx` |
| Servidor Filesystem (cap. 3) | 2.4.2 | Vía `npx` |

Cada ejemplo del repositorio lleva sus versiones fijadas en su `pyproject.toml`, así que funcionan aunque salgan otras nuevas.

### Claude

| Qué | Plan gratuito | Dónde (diciembre de 2026) |
|---|---|---|
| Conectores del directorio | Sí, probado hasta el inicio de sesión (la ayuda dice que son de pago) | **Plugins > Conectores** |
| Conectores personalizados | Solo uno | **Plugins > Añadir > Añadir conector personalizado** |
| Conectores de Google | Sí: Gmail, Calendar y Drive (probados) | **Plugins > Conectores** |
| Servidores locales | Sí, en Claude Desktop | Ver abajo |
| Skills | Sí | **Plugins > Añadir > Subir plugin** |
| Claude Code | No: Pro o superior | En la terminal: `claude` |
| API de Claude | Aparte, sin nivel gratuito | Compra mínima de 5 $ |

Algunos detalles que te ahorrarán tiempo:

- **Encender y apagar conectores en un chat:** en la caja del chat, **+ > Plugins > Conectores**.
- **Permisos de cada herramienta:** en **Plugins**, abre la ficha del conector y entra en la pestaña **Permisos**.
- **Skills:** necesitan activada **Crear y editar archivos**, en tu nombre > **Ajustes > Capacidades**. En algunas versiones se llama «Ejecución de código y creación de archivos».
- **Versión anterior de la interfaz:** si ves **Personalizar** en vez de **Plugins**, las skills están en **Personalizar > Skills > + > Crear skill > Subir una skill**.
- **Las skills son de tu cuenta:** si usas dos cuentas, súbelas en cada una.

> **Nota:**
> Los conectores personalizados se conectan desde los servidores de Anthropic, no desde tu ordenador. Por eso un servidor en tu equipo no vale tal cual: tiene que estar publicado en internet, con HTTPS, como en el capítulo 11.

#### Claude Desktop

| Qué | Dónde |
|---|---|
| Extensiones (servidores con un clic) | **Plugins**, ficha de la extensión |
| Configuración a mano | Tu nombre > **Ajustes > Aplicación de escritorio > Extensiones > Gestionar > Servidores MCP locales > Editar configuración** |
| Registros de un servidor | En **Servidores MCP locales**, selecciónalo > **Ver registros** |
| Servidores locales en un chat | **+ > Plugins > Conectores** |
| Salir del todo | Menú ☰ > **Archivo > Salir** (la X no basta) |

El archivo de configuración está, en Windows, en la carpeta `%APPDATA%\Claude\`. Pero no lo busques a mano: **Editar configuración** te lleva siempre al bueno.

### Otras aplicaciones

| Aplicación | MCP | Skills | Notas |
|---|---|---|---|
| VS Code + Copilot Free | Sí | Sí | Con el arnés **Local** (cap. 5) |
| Claude Code | Sí | Sí | Pro o superior |
| ChatGPT | Solo planes de empresa y Pro | Sí | Ver abajo |
| App de Gemini | No en España | — | Ver abajo |

**MCP Apps (cap. 12).** Qué aplicaciones muestran las páginas interactivas lo recoge la tabla de compatibilidad de la web de MCP, que mantiene la comunidad: `modelcontextprotocol.io/extensions/client-matrix`.

**VS Code y GitHub Copilot.** Lo ensayé con VS Code 1.149, Copilot Chat 0.77 y una cuenta Free nueva:

- Lee el `.mcp.json` de la raíz de la carpeta, el mismo que escribe Claude Code. El antiguo `.vscode/mcp.json` está marcado como obsoleto.
- Los servidores salen en el chat, en **Abrir personalizaciones > Servidores MCP**, grupo «Workspace».
- **Con Copilot Free, elige el arnés Local.** El arnés Copilot da un error 403 «not licensed». Con una cuenta recién creada también puede salir ese error los primeros minutos: recarga la ventana.
- En modo restringido no arranca los servidores: confía en la carpeta.

**ChatGPT.** Los servidores MCP propios se añaden en **Plugins > + > Add custom MCP server** (HTTPS), solo en la web. Business, Enterprise y Edu los usan completos; Pro, solo para leer. La ayuda oficial no menciona Free, Go ni Plus: no cuentes con ellos.

**Gemini.** La app de Gemini solo admite apps personalizadas por URL en EE. UU., para mayores de 18 años, con cuenta personal y en inglés: hoy no está disponible en España. Y Gemini CLI dejó de servir a los usuarios gratuitos en junio de 2026; su sustituto, Antigravity CLI, queda fuera del libro.

### Servicios externos del libro

| Servicio | Qué pide | Lo que hay que saber |
|---|---|---|
| AEMET OpenData (cap. 10) | Clave gratuita por correo | Ver abajo |
| Cloudflare Quick Tunnels (cap. 11) | Nada, ni cuenta | Ver abajo |
| Ollama (cap. 18) | Nada | El modelo ocupa unos 2,5 GB |
| Conectores de Google (cap. 4) | Gmail, Calendar y Drive, también con el plan gratuito | Valen con una cuenta @gmail.com normal |

**AEMET OpenData:**

- **La clave caduca.** El correo de alta que recibí en diciembre de 2026 dice que vale tres meses, aunque sus preguntas frecuentes antiguas decían que no caducaba.
- **Hasta 40 peticiones por minuto**, según sus preguntas frecuentes. En mis ensayos me cortó antes: unas veinte en un cuarto de hora.
- **La dirección de los datos dura poco.** Al minuto aún valía; a los once, respondía «datos expirados».

**Cloudflare Quick Tunnels:**

- **Dirección nueva cada vez** que abres el túnel, sin garantías: solo para pruebas.
- **No admiten SSE**, por eso el servidor del capítulo 11 responde en JSON.

> **Seguridad:**
> Un servidor publicado con un túnel rápido no tiene inicio de sesión. Para usar uno de verdad con datos tuyos, necesita autenticación (la especificación usa OAuth 2.1). Eso queda fuera del libro.

### Qué está obsoleto

Si un tutorial usa algo de esta lista, es de antes de la versión 2 (julio de 2026):

| Obsoleto | Lo de ahora | Más en |
|---|---|---|
| `from mcp.server.fastmcp import FastMCP` | `from mcp.server import MCPServer` | Anexo C |
| Transporte HTTP+SSE (direcciones `/sse`) | Streamable HTTP (`/mcp`) | Cap. 11 |
| Saludo `initialize` y sesiones | Protocolo sin estado | Anexo C |
| `.vscode/mcp.json` | `.mcp.json` en la raíz | Cap. 5 |
| Servidores de referencia de GitHub, Slack, Google Drive… | Los oficiales de cada empresa | Cap. 2 |

Los antiguos servidores de referencia (GitHub, Google Drive, Slack, PostgreSQL, SQLite, Puppeteer y Brave) están **archivados**: no los instales. Siguen vivos Everything, Fetch, Filesystem, Git, Memory, Sequential Thinking y Time.
