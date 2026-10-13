def supermarket():
    consumo = float(input("Ingrese consumo: "))

    if consumo > 1000:
        if consumo < 3000:
            total = consumo - (0.1 * consumo)
        elif consumo <= 5000:
            total = consumo - (0.2 * consumo)
        else:
            total = consumo - (0.3 * consumo)
    else:
        total = consumo

    print(f"Su pago total fue: {total:.2f}")

supermarket()