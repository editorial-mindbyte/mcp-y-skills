# Skills de ejemplo

| Carpeta | Qué hace | Clase |
|---|---|---|
| `actas-reunion` | Convierte notas de una reunión en un acta con tu formato | 21 |
| `factura-simple` | Facturas de autónomo con plantilla; las cuentas las hace un script | 22 |
| `informe-gastos` | Informe mensual con el servidor de gastos (MCP) | 23 |

Para crear la tuya, copia [PLANTILLA_SKILL.md](PLANTILLA_SKILL.md) en una carpeta nueva como `SKILL.md`.

## Cómo subir una skill a Claude
1. Activa **Ejecución de código y creación de archivos** en la configuración de Claude.
2. Comprime la **carpeta** de la skill (no solo su contenido): dentro del zip tiene que estar
   `actas-reunion/SKILL.md`.

   ```powershell
   Compress-Archive -Path actas-reunion -DestinationPath actas-reunion.zip   # Windows
   ```
   ```bash
   zip -r actas-reunion.zip actas-reunion                                     # macOS / Linux
   ```
3. En Claude, en el apartado de skills, crea una skill nueva, elige **subir una skill** y
   selecciona el zip.

El nombre de la carpeta tiene que coincidir con el `name` del `SKILL.md`.

## informe-gastos necesita datos de dos meses
La skill compara con el mes anterior. Usa la hoja de `ejemplos/03-recursos-y-prompts/gastos.csv`,
que trae octubre y noviembre de 2026, apuntando a ella con la variable `GASTOS_CSV`.

Antes de subir una skill que no has escrito tú, léela entera: también lleva instrucciones y
programas.
