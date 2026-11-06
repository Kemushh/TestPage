def cajero_automatico():
    print("------------ Cajero Automático ------------")
    saldo = float(input("Ingrese su saldo disponible: "))
    retirado_hoy = float(input("Ingrese el monto ya retirado hoy: "))
    answer = input("¿La tarjeta es de este banco? [s] [n]: ").strip().lower()
    retiro = int(input("Ingrese el monto a retirar: "))
    
    comision = 0.0
    if answer == 'n':
        comision = 30.0
        print("Aviso: Se aplicará una comisión de $30 por uso de otro banco.")
        
    print("\n--- Resultados ---")
    if retiro <= 0:
        print("El monto a retirar debe ser mayor que cero.")
    elif retiro % 100 != 0:
        print("Operación cancelada: no es múltiplo de 100.")
    elif (retirado_hoy + retiro) > 9000:
        disponible_hoy = 9000 - retirado_hoy
        print(f"Excede el límite diario; aún puede retirar ${disponible_hoy:.0f}")
    elif (retiro + comision) > saldo:
        necesita = retiro + comision
        print(f"Fondos insuficientes: necesita ${necesita:.0f}")
    else:
        saldo_restante = saldo - (retiro + comision)
        
        billetes_500 = retiro // 500
        resto = retiro % 500
        
        billetes_200 = resto // 200
        resto = resto % 200
        
        billetes_100 = resto // 100
        
        desglose = ""
        if billetes_500 > 0:
            desglose += f"{billetes_500} x $500"
        if billetes_200 > 0:
            if desglose != "":
                desglose += ", "
            desglose += f"{billetes_200} x $200"
        if billetes_100 > 0:
            if desglose != "":
                desglose += ", "
            desglose += f"{billetes_100} x $100"
            
        print(f"Billetes entregados: {desglose}; saldo ${saldo_restante:.0f}")

cajero_automatico()