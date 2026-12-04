---
name: informe-gastos
description: Prepara el informe mensual de gastos personales comparando con el mes anterior y con tres consejos de ahorro. Úsala cuando el usuario pida el informe, el resumen o el balance de sus gastos de un mes. Necesita el servidor MCP de gastos (herramientas resumen_mes y buscar_gastos).
---

# Informe mensual de gastos

## Pasos
1. Averigua el mes (AAAA-MM). Si el usuario dice «este mes» o «el mes pasado», calcúlalo a
   partir de la fecha de hoy; si hay dudas, pregunta.
2. Llama a `resumen_mes` con ese mes y con el mes anterior.
3. Llama a `buscar_gastos` con el mes pedido para ver los gastos concretos.
4. Si el mes no tiene gastos, dilo y no hagas el informe.

## Formato del informe

```
# Gastos de <mes en letra> de <año>

**Total:** <importe> € (<+/- diferencia> € respecto a <mes anterior>)

| Categoría | Este mes | Mes anterior | Diferencia |
|---|---:|---:|---:|

## Lo que más ha pesado
- <los 3 gastos más altos, con fecha y concepto>

## Tres consejos para el mes que viene
1. <consejo concreto basado en los datos, con una cifra>
```

## Reglas
- Importes con dos decimales, coma decimal y el símbolo €. Las categorías, en el orden de la
  tabla de mayor a menor gasto este mes.
- Si una categoría no aparece en uno de los dos meses, pon 0,00 €.
- Los consejos salen de los datos («la comida ha subido 12 €: …»), nada de consejos genéricos.
- No anotes ni cambies gastos: este informe solo lee (nunca uses `anotar_gasto`).
