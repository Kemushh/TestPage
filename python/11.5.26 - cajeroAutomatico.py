def main():
    saldo = float(input("------------ Cajero Automático ------------\n\nIngrese su saldo disponible\n\n"))
    retirado_hoy = float(input("\nIngrese el monto ya retirado hoy\n\n"))
    answer = input("\nLa tarjeta es de este banco?\n\n[Si] s\n[No] n\n\n").strip().lower()
    retiro = int(input("\nIngrese el monto a retirar\n\n"))
    
    comision = 0.0
    if answer == 'n':
        comision = 30.0
        print("\n== Se aplicará una comisión de $30 por uso de otro banco ==")
        
    print("\n--- Resultados ---")
    if retiro <= 0:
        print("\nEl monto a retirar debe ser mayor que cero")
    elif retiro % 100 != 0:
        print("\nOperación cancelada. No es múltiplo de 100")
    elif (retirado_hoy + retiro) > 9000:
        disponible_hoy = 9000 - retirado_hoy
        print(f"\nExcede el límite diario. No puede retirar ${disponible_hoy:.0f}")
    elif (retiro + comision) > saldo:
        necesita = retiro + comision
        print(f"\nFondos insuficientes. Necesita ${necesita:.0f}")
    else:
        saldo_restante = saldo - (retiro + comision)
        
        quinientos_billetes = retiro // 500
        resto = retiro % 500
        
        docientos_billetes = resto // 200
        resto = resto % 200
        
        cien_billetes = resto // 100
        
        desglose = ""
        if quinientos_billetes > 0:
            desglose += f"{quinientos_billetes} x $500"
        if docientos_billetes > 0:
            if desglose != "":
                desglose += ", "
            desglose += f"{docientos_billetes} x $200"
        if cien_billetes > 0:
            if desglose != "":
                desglose += ", "
            desglose += f"{cien_billetes} x $100"
            
        print(f"\nEntregados: {desglose}\n\nsaldo ${saldo_restante:.0f}")

main()