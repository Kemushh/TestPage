def compra_empresa():
    monto = float(input("Ingrese el monto total de la compra: "))

    if monto > 500000:
        inversion = monto * 0.55
        banco = monto * 0.30
        credito = monto * 0.15
    else:
        inversion = monto * 0.70
        banco = 0.0
        credito = monto * 0.30

    interes = credito * 0.20

    print(f"Inversión de capital propio: ${inversion:.2f}")
    print(f"Préstamo bancario: ${banco:.2f}")
    print(f"Crédito del fabricante: ${credito:.2f}")
    print(f"Intereses a pagar por el crédito: ${interes:.2f}")

compra_empresa()