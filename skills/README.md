# Skills de ejemplo

| Carpeta | Qué hace | Capítulo |
|---|---|---|
| `actas-reunion` | Convierte notas de una reunión en un acta con tu formato | 14 |
| `factura-simple` | Facturas de autónomo con plantilla; las cuentas las hace un script | 15 |
| `informe-gastos` | Informe mensual con el servidor de gastos (MCP) | 16 |
| `resumen-semanal` | Notas sueltas de la semana → resumen con tu formato (trabajo o personal) | Curso, clase 22 |

**resumen-semanal** ya trae la descripción afinada (versión 2). En la clase 22 se parte de la primera,
«Úsala cuando el usuario pida resumir su semana»: con ella, «Resume esto para el grupo de la comunidad» no
cargaba la skill. Si quieres repetir la prueba de la clase, pon esta `description` y súbela:

    description: Convierte notas sueltas de la semana en un resumen con tu formato: lo importante, hecho, en marcha, bloqueos y próxima semana. Úsala cuando el usuario pida resumir su semana.

Para crear la tuya, copia [PLANTILLA_SKILL.md](PLANTILLA_SKILL.md) en una carpeta nueva como `SKILL.md`.

## Cómo subir una skill a Claude
Funciona en todos los planes, también en el gratuito.

1. Activa «Crear y editar archivos» en Ajustes > Capacidades.
2. Comprime la **carpeta** de la skill (no solo su contenido): dentro del zip tiene que estar
   `actas-reunion/SKILL.md`.
   - Windows: botón derecho sobre la carpeta > Mostrar más opciones > Enviar a > Carpeta comprimida (en zip), o en la terminal:
     `tar -a -c -f actas-reunion.zip actas-reunion`
   - macOS: botón derecho > Comprimir «actas-reunion». Linux: `zip -r actas-reunion.zip actas-reunion`

   No uses `Compress-Archive` de Windows PowerShell 5.1: guarda las rutas con `\` y el zip
   puede no subirse bien.
3. En Claude: Plugins > Añadir > Subir plugin, y elige el zip (en la versión anterior de la app:
   Personalizar > Skills).
4. Comprueba que su ficha pone «Añadido» (si la deshabilitaste, vuelve a activarla desde su menú ···).

Para cambiarla: corrige el `SKILL.md`, vuelve a comprimir la carpeta y, en Plugins > Skills, menú ··· de la
skill > Subir nueva versión. La versión anterior queda en el historial.

Reglas de Claude al subir: el nombre de la carpeta tiene que coincidir con el `name` del
`SKILL.md`, y la `description` puede tener como mucho **200 caracteres** (el estándar admite 1024).

## informe-gastos necesita datos de dos meses
La skill compara con el mes anterior. Usa la hoja de `ejemplos/03-recursos-y-prompts/gastos.csv`,
que trae octubre y noviembre de 2026, apuntando a ella con la variable `GASTOS_CSV`.

Antes de subir una skill que no has escrito tú, léela entera: también lleva instrucciones y
programas.
