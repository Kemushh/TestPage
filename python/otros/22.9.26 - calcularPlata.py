def calcular_plata():
    consume = float(input("¿Cuanto dinero en compras? "))
    
    if consume > 1000:
        total = consume - (consume * 0.1)
        print("Se ha aplicado un descuento del 10%")
    else:
        total = consume
        
    print(f"Total a pagar es {total}")

calcular_plata()