---
name: factura-simple
description: Prepara facturas sencillas de autónomo en España a partir de una lista de conceptos e importes, con IVA y retención de IRPF calculados con un script. Úsala cuando el usuario pida hacer, preparar o calcular una factura.
---

# Factura sencilla

1. Reúne los datos: cliente (nombre y NIF), número de factura, fecha y las líneas
   (concepto e importe sin IVA). Si falta alguno, pregúntalo.
2. Calcula los totales **siempre con el script**, nunca de cabeza:

   ```
   python scripts/totales.py "Diseño del logotipo;450" "Tarjetas de visita;120"
   ```

   Opciones: `--iva 21` (por defecto 21) y `--irpf 15` (por defecto 15; `--irpf 0` si el
   usuario dice que no aplica retención). El script devuelve JSON con la base, el IVA,
   la retención y el total.
3. Rellena la plantilla `assets/plantilla.md` con los datos y los números del script, sin
   cambiar su formato. Los importes, con dos decimales, coma decimal y el símbolo €.
4. Termina recordando que es un borrador: debe revisarlo antes de enviarlo y comprobar
   los tipos de IVA e IRPF que le corresponden.
