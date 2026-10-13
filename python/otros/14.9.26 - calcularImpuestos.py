def calcular_impuestos():
    ganancia_neta = float(input("Ingrese su ganancia neta: "))
    rendimiento = float(input("Ingrese el rendimiento mensual: "))
    
    ganancia_rendimiento = ganancia_neta * (rendimiento * 12)
    print(ganancia_rendimiento)

calcular_impuestos()