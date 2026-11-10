def salario_semanal():
    horas = float(input("Ingrese las horas trabajadas en la semana: "))

    if horas <= 40:
        pago = horas * 16
    else:
        extra = horas - 40
        pago = (40 * 16) + (extra * 20)

    print(f"El salario semanal total es de: ${pago:.2f}")

salario_semanal()