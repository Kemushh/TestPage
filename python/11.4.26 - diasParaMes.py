def dias_fin_mes():
    print("")
    dia = int(input("------------ Calculadora de Fin de Mes ------------\n\nProporciona el día actual\n\n"))
    mes = int(input("\nProporciona el mes actual\n\n"))
    actually_year = int(input("\nProporciona el año actual\n\n"))
    
    print("\n--- Resultados ---\n\n")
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
            print(f"\nDía no válido: este mes tiene {dias_mes} días\n")
        else:
            faltan = dias_mes - dia
            if faltan == 0:
                print("\nFin de mes. Día de pago.\n")
            else:
                print(f"\nEl mes tiene {dias_mes} días y faltan {faltan}\n")

dias_fin_mes()