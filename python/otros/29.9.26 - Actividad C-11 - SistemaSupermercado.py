def sistema_supermercado():
    consumo = float(input("De cuanto fue su compra: "))
    descuento = 0.0

    if consumo > 5000:
        descuento = consumo * 0.30
    elif consumo > 3000:
        descuento = consumo * 0.20
    elif consumo > 1000:
        descuento = consumo * 0.10

    total = consumo - descuento
    print(f"Su pago fue: {total} pesos")

sistema_supermercado()