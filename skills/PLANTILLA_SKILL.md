---
name: nombre-de-tu-skill
description: Qué hace la skill y CUÁNDO usarla, con las palabras que usarías al pedirla. Como mucho 200 caracteres (es el límite de Claude).
---

# Título de la tarea

Una o dos frases: para qué sirve y qué resultado tiene que dar.

## Pasos
1. Qué averiguar o pedir primero (si falta un dato, pregunta antes de inventarlo).
2. Qué hacer después.
3. Si hay un script: ejecuta `scripts/mi_script.py` con … y usa su resultado (no hagas las cuentas a mano).

## Formato del resultado

```
# <Título>

**Fecha:** <AAAA-MM-DD>

## <Sección>
- <punto>
```

## Reglas
- Lo que SIEMPRE hay que hacer (por ejemplo: importes con coma decimal y el símbolo €).
- Lo que NUNCA hay que hacer (por ejemplo: no envíes nada sin que lo confirme).
- Qué hacer si falta información.

## Ejemplo
**Entrada:** <un ejemplo corto de lo que te dan>

**Salida:** <cómo debe quedar>

<!--
Antes de subirla:
- La carpeta se llama igual que «name»: nombre-de-tu-skill/SKILL.md
- name: minúsculas, números y guiones; hasta 64 caracteres; sin guion al principio ni al final ni dos seguidos.
- description: hasta 200 caracteres en Claude (el estándar admite 1024); di qué hace y cuándo usarla.
- Opcional: scripts/ (programas), references/ (documentación que se lee si hace falta), assets/ (plantillas, imágenes).
- Mantén este archivo por debajo de 500 líneas; lo largo, a references/.
- Comprime la CARPETA (no solo su contenido) y súbela en Claude: Plugins > Añadir > Subir plugin.
Después de subirla (clase 22): pruébala con tres peticiones escritas de forma distinta, cada una en un chat nuevo.
Si alguna no la usa, añade a la description las palabras de esa petición y, en Plugins > Skills, menú ··· > Subir nueva versión.
-->
