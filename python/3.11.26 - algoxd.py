
monto = float(input("Ingrese el monto acumulado"))

if monto > 998:
    total = monto
    print(f"Precio total: {monto}")
else:
    largo = float(input("Ingrese lo largo del paquete"))
    ancho = float(input("Ingrese lo ancho del paquete"))
    alto = float(input("Ingrese lo alto del paquete"))
    peso = float(input("Ingrese lo peso del paquete"))

    volumen = (largo * ancho * alto) / 5000
    if volumen > peso:
        total = volumen
    else:
        total = peso