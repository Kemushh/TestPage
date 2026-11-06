import math

def calcular_gasolina():
    print("------------ Calculadora de Viaje ------------")
    rendimiento = float(input("Ingrese el rendimiento del auto (km por litro): "))
    litros = float(input("Ingrese los litros actuales en el tanque: "))
    distancia = float(input("Ingrese la distancia del viaje (en km): "))
    precio = float(input("Ingrese el precio por litro de gasolina: "))
    
    autonomia = litros * rendimiento
    
    print("\n--- Resultados ---")
    if autonomia >= distancia:
        sobra = autonomia - distancia
        print(f"Llega con {sobra:.0f} km de sobra")
        if sobra < 50:
            print("Aviso: Llegarás en reserva (menos de 50 km de autonomía restante).")
    else:
        falta_km = distancia - autonomia
        litros_cargar = math.ceil((falta_km + 50) / rendimiento)
        costo_total = litros_cargar * precio
        print(f"No llega: faltan {falta_km:.0f} km; cargar {litros_cargar} L por ${costo_total:.2f}")

calcular_gasolina()