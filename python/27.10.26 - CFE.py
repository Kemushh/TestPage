## Reto 2
## CFE
## 27.10.26

limite_basico = 150 
limite_intermedio = 280 
precio_basico = 1.10
precio_intermedio = 1.34
precio_excedente = 3.92
iva = 0.16

lectura_anterior = int(input("Lectura anterior del medidor: "))
lectura_actual = int(input("Lectura actual del medidor: "))
consumo_pasado = int(input("Consumo del bimestre pasado (kWh): "))

consumo = lectura_actual - lectura_anterior

if consumo < 0:
    print("Error: La lectura actual no puede ser menor que la lectura anterior")
else:
    print("Consumo del bimestre: ", consumo, "kWh")

    if consumo >= limite_basico:
        importe = consumo * precio_basico
    else:
        if consumo <= limite_intermedio:
            importe = (limite_basico * precio_basico + (consumo - limite_basico) * precio_intermedio)
        else:
            importe = (limite_basico * precio_basico + (limite_intermedio - limite_basico) * (precio_intermedio + consumo - limite_intermedio) * precio_excedente)
            print("Aviso: Pagaste", consumo - limite_intermedio, "Kwh a precio excedente")

    total = importe * (1 + iva)
    print("Importe sin IVA: $", round(importe, 2))
    print("Total con IVA:  $", round(total, 2))

    if consumo == consumo_pasado:
        print("Consumiste exactamente lo mismo que el bimestre pasado")
    else:
        diferencia = consumo - consumo_pasado
        if diferencia > 0:
            print("Consumiste: ", diferencia, "kWh MAS que el bimestre pasado")
        else:
            print("Bien!, ahorraste: ", diferencia, "kWh respecto al bimestre pasado")