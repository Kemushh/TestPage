import math

def calcular_gasolina():
    rendimiento = float(input("------------ Calculadora de Viaje ------------\n\nIngrese el rendimiento del auto\n\n"))
    litros = float(input("\nIngrese la cantidad en litos de gasolina\n\n"))
    distancia = float(input("\nIngrese la distancia del viaje\n\n"))
    precio = float(input("\nIngrese el precio por litro de gasolina\n\n"))
    
    autonomia = litros * rendimiento
    
    print("\n----- Datos de salida -----\n")
    if autonomia >= distancia:
        sobra = autonomia - distancia
        print(f"Llega con {sobra:.0f} km de sobra, con reserva")
    else:
        falta_km = distancia - autonomia
        litros_cargar = math.ceil((falta_km + 50) / rendimiento)
        costo_total = litros_cargar * precio
        print(f"No llega, faltan {falta_km:.0f} km, se necesita cargar {litros_cargar} L por ${costo_total:.2f}")

calcular_gasolina()