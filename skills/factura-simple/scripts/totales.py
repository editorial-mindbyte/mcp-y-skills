"""Calcula los totales de una factura: base, IVA,
retención de IRPF y total.

Uso:
  python scripts/totales.py "Concepto;importe" ...
         [--iva 21] [--irpf 15]

Los importes van sin IVA, con coma o punto decimal
(«450,50» o «450.50»). También valen los puntos de
miles: «1.200» o «1.200,50».
"""
import argparse
import json
import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation


def euros(valor: Decimal) -> Decimal:
    """Redondea a céntimos, como en una factura."""
    return valor.quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def leer_importe(texto: str) -> Decimal | None:
    """«1.200,50», «1200.50» o «1.200 €» → Decimal."""
    texto = texto.replace("€", "").strip()
    if "," in texto:
        # Coma decimal: los puntos son de miles.
        texto = texto.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", texto):
        # «1.200» o «12.000.000»: puntos de miles.
        texto = texto.replace(".", "")
    try:
        return Decimal(texto)
    except InvalidOperation:
        return None


def leer_linea(texto: str) -> dict:
    """«Logotipo;450» → concepto e importe."""
    concepto, _, importe = texto.rpartition(";")
    if not concepto:
        raise ValueError(
            f"Falta el «;» en «{texto}». "
            'Formato: "Concepto;importe"'
        )
    numero = leer_importe(importe.strip())
    if numero is None:
        raise ValueError(
            f"Importe no válido en «{texto}». "
            "Escríbelo así: 1200 o 1200,50"
        )
    return {"concepto": concepto.strip(),
            "importe": euros(numero)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lineas", nargs="+",
                   help='"Concepto;importe"')
    p.add_argument("--iva", type=Decimal,
                   default=Decimal("21"))
    p.add_argument("--irpf", type=Decimal,
                   default=Decimal("15"))
    a = p.parse_args()

    try:
        lineas = [leer_linea(t) for t in a.lineas]
    except ValueError as error:
        p.error(str(error))

    base = euros(sum(l["importe"] for l in lineas))
    iva = euros(base * a.iva / 100)
    irpf = euros(base * a.irpf / 100)
    resultado = {
        "lineas": [
            {"concepto": l["concepto"],
             "importe": str(l["importe"])}
            for l in lineas
        ],
        "base": str(base),
        "iva_porcentaje": str(a.iva),
        "iva": str(iva),
        "irpf_porcentaje": str(a.irpf),
        "irpf": str(irpf),
        "total": str(base + iva - irpf),
    }
    print(json.dumps(resultado, ensure_ascii=False,
                     indent=2))


if __name__ == "__main__":
    main()
