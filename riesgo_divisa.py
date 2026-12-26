"""
Calculadora de riesgo de tipo de cambio y cobertura con forward.

Para una empresa europea que va a cobrar o pagar en divisa extranjera
dentro de unos meses, calcula:
  1. El tipo forward teórico (paridad cubierta de tipos de interés).
  2. Cuántos euros cobraría o pagaría en distintos escenarios de tipo
     de cambio si NO se cubre.
  3. Cuántos euros cobraría o pagaría si se cubre con un forward.

Convención de cotización: EUR/XXX = unidades de divisa extranjera por
1 euro (por ejemplo, EUR/USD = 1,08 significa que 1 € vale 1,08 $).

Uso:
    python riesgo_divisa.py
"""

ESCENARIOS = [-20, -10, -5, 0, 5, 10, 20]  # variación del tipo EUR/XXX en %


def tipo_forward(spot, interes_eur, interes_ext, meses):
    """Tipo forward por paridad cubierta de tipos de interés.

    spot: tipo de contado EUR/XXX (divisa extranjera por 1 euro)
    interes_eur: tipo de interés anual del euro en %
    interes_ext: tipo de interés anual de la divisa extranjera en %
    meses: plazo hasta el cobro o pago

    F = S · (1 + r_ext · t) / (1 + r_eur · t), con interés simple y t en años.
    """
    t = meses / 12
    return spot * (1 + interes_ext / 100 * t) / (1 + interes_eur / 100 * t)


def a_euros(importe_ext, tipo):
    """Convierte un importe en divisa extranjera a euros."""
    return importe_ext / tipo


def escenarios(importe_ext, spot, forward):
    """Devuelve, para cada escenario, el tipo futuro, los euros sin cubrir,
    los euros con forward y la diferencia entre ambos."""
    euros_cubierto = a_euros(importe_ext, forward)
    filas = []
    for variacion in ESCENARIOS:
        tipo_futuro = spot * (1 + variacion / 100)
        euros_sin_cubrir = a_euros(importe_ext, tipo_futuro)
        filas.append((variacion, tipo_futuro, euros_sin_cubrir,
                      euros_cubierto, euros_sin_cubrir - euros_cubierto))
    return filas


def euros(x):
    """Formatea un número en euros al estilo español: 1.234,56 €"""
    texto = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{texto} €"


def num(x, decimales=4):
    """Formatea un número con coma decimal."""
    return f"{x:.{decimales}f}".replace(".", ",")


def pedir_numero(mensaje):
    """Pide un número por teclado; acepta coma o punto decimal."""
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Introduce un número válido.")


def main():
    print("=== Calculadora de riesgo de tipo de cambio ===")
    divisa = input("Divisa extranjera (p. ej. USD): ").strip().upper() or "USD"
    while True:
        operacion = input("¿Vas a COBRAR o a PAGAR en esa divisa? (c/p): ").strip().lower()
        if operacion in ("c", "p"):
            break
    importe = pedir_numero(f"Importe en {divisa}: ")
    spot = pedir_numero(f"Tipo de contado EUR/{divisa} hoy ({divisa} por 1 €): ")
    meses = pedir_numero("Plazo hasta el cobro/pago (meses): ")
    r_eur = pedir_numero("Tipo de interés anual del euro (%): ")
    r_ext = pedir_numero(f"Tipo de interés anual del {divisa} (%): ")

    forward = tipo_forward(spot, r_eur, r_ext, meses)
    cobro = operacion == "c"
    verbo = "cobras" if cobro else "pagas"

    print()
    print(f"Tipo forward EUR/{divisa} a {num(meses, 0)} meses: {num(forward)}")
    print(f"Con forward {verbo} seguro: {euros(a_euros(importe, forward))}")
    print(f"Al tipo de hoy serían:     {euros(a_euros(importe, spot))}")

    print(f"\nEscenarios si NO te cubres (variación del EUR/{divisa}):")
    print(f"{'Var.':>6} {'Tipo':>9} {'Sin cubrir':>16} {'Con forward':>16} {'Diferencia':>16}  Mejor opción")
    for variacion, tipo, sin_cubrir, cubierto, dif in escenarios(importe, spot, forward):
        # Si cobras, más euros es mejor; si pagas, menos euros es mejor.
        if abs(dif) < 0.005:
            mejor = "igual"
        elif (dif > 0) == cobro:
            mejor = "sin cubrir"
        else:
            mejor = "forward"
        print(f"{variacion:>+5}% {num(tipo):>9} {euros(sin_cubrir):>16} "
              f"{euros(cubierto):>16} {euros(dif):>16}  {mejor}")

    print("\nNota: si el euro se aprecia (variación positiva), los "
          f"{divisa} valen menos euros: perjudica al que cobra y beneficia al que paga.")


if __name__ == "__main__":
    main()
