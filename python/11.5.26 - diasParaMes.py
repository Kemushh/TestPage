def dias_fin_mes():
    print("------------ Calculadora de Fin de Mes ------------")
    dia = int(input("Proporciona el día actual: "))
    mes = int(input("Proporciona el mes actual (1-12): "))
    actually_year = int(input("Proporciona el año actual: "))
    
    print("\n--- Resultados ---")
    if mes < 1 or mes > 12:
        print("Mes no válido")
    else:
        if mes == 2:
            if (actually_year % 4 == 0 and actually_year % 100 != 0) or (actually_year % 400 == 0):
                dias_mes = 29
            else:
                dias_mes = 28
        elif mes <= 7:
            if mes % 2 != 0:
                dias_mes = 31
            else:
                dias_mes = 30
        else:
            if mes % 2 == 0:
                dias_mes = 31
            else:
                dias_mes = 30
                
        if dia < 1 or dia > dias_mes:
            print(f"Día no válido: este mes tiene {dias_mes} días")
        else:
            faltan = dias_mes - dia
            if faltan == 0:
                print("¡Hoy es fin de mes! Día de pago.")
            else:
                print(f"El mes tiene {dias_mes} días; faltan {faltan}")

dias_fin_mes()