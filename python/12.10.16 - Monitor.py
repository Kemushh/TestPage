def main():
    dispositivos_nombre = []
    dispositivos_watts = []
    dispositivos_horas = []
    dispositivos_consumo_mensual = []
    
    presupuesto = 0.0
    lectura = 0.0
    
    precio_basico = 0.851
    precio_intermedio_bajo = 1.051
    precio_intermedio_alto = 2.558
    precio_excedente = 4.041
    
    while True:
        print("------------ Monitor ------------")
        print("[1] Añadir dispositivo")
        print("[2] Consumo y costo mensual por dispositivo")
        print("[3] Consumo y pago total mensual")
        print("[4] Configuracion")
        print("[5] Precios")
        print("[6] Salir")
        print("")
        
        respuesta = input()
        
        if respuesta == '1':
            print("------------ Añadir dispositivo ------------")
            while True:
                nombre = input("Nombre del dispositivo:\n")
                dispositivos_nombre.append(nombre)
                
                watts = float(input("Potencia del dispositivo (en Watts):\n"))
                dispositivos_watts.append(watts)
                
                horas = float(input("Horas de uso al día:\n"))
                dispositivos_horas.append(horas)
                
                consumo_mensual = ((watts * horas) / 1000) * 30
                dispositivos_consumo_mensual.append(consumo_mensual)
                
                while True:
                    answer = input("¿ingresar otro dispositivo? [si] [no]\n").strip().lower()
                    if answer == 'si':
                        break
                    elif answer == 'no':
                        break
                    else:
                        print("Opcion invalida")
                
                if answer == 'no':
                    break

        elif respuesta == '2':
            print("-------- Dispositivos --------")
            if len(dispositivos_nombre) == 0:
                print("No hay dispositivos registrados.")
            else:
                total_consumo = sum(dispositivos_consumo_mensual)
                pago_total = 0.0
                
                if total_consumo <= 300:
                    pago_total = total_consumo * precio_basico
                else:
                    pago_total = 300 * precio_basico
                    if total_consumo <= 1200:
                        pago_total += (total_consumo - 300) * precio_intermedio_bajo
                    else:
                        pago_total += 900 * precio_intermedio_bajo
                        if total_consumo <= 2500:
                            pago_total += (total_consumo - 1200) * precio_intermedio_alto
                        else:
                            pago_total += 1300 * precio_intermedio_alto
                            pago_total += (total_consumo - 2500) * precio_excedente
                
                for i in range(len(dispositivos_nombre)):
                    print(f"Dispositivo: {dispositivos_nombre[i]}")
                    print(f"Consumo Mensual: {dispositivos_consumo_mensual[i]:.2f} kWh")
                    if total_consumo > 0:
                        porcentaje_consumo = dispositivos_consumo_mensual[i] / total_consumo
                        costo_dispositivo = porcentaje_consumo * pago_total
                        print(f"Costo estimado mensual: ${costo_dispositivo:.2f}")
                    print("------------------------")

        elif respuesta == '3':
            print("------------ Consumo Total Mensual ------------")
            if len(dispositivos_nombre) == 0:
                print("No hay dispositivos registrados.")
            else:
                total_consumo = sum(dispositivos_consumo_mensual)
                print(f"Consumo total mensual: {total_consumo:.2f} kWh")
                
                pago_total = 0.0
                if total_consumo <= 300:
                    pago_total = total_consumo * precio_basico
                else:
                    pago_total = 300 * precio_basico
                    if total_consumo <= 1200:
                        pago_total += (total_consumo - 300) * precio_intermedio_bajo
                    else:
                        pago_total += 900 * precio_intermedio_bajo
                        if total_consumo <= 2500:
                            pago_total += (total_consumo - 1200) * precio_intermedio_alto
                        else:
                            pago_total += 1300 * precio_intermedio_alto
                            pago_total += (total_consumo - 2500) * precio_excedente
                
                print(f"Total estimado a pagar al mes: ${pago_total:.2f}")
                
                if presupuesto > 0:
                    if pago_total > presupuesto:
                        print(f"El consumo estimado (${pago_total:.2f}) excede tu presupuesto de ${presupuesto:.2f}")
                    else:
                        print(f"Dentro del presupuesto fijado (${presupuesto:.2f})")
                else:
                    print("No se ha configurado un presupuesto. Ve a la opción 4 para establecerlo.")
            print("")

        elif respuesta == '4':
            while True:
                print("------------ Configuración ------------")
                print("[1] Establecer Presupuesto fijo mensual")
                print("[2] Asignar lectura anterior")
                print("[3] Salir")
                
                respuesta_conf = input()
                
                if respuesta_conf == '1':
                    presupuesto = float(input("Ingresa tu presupuesto mensual en dinero:\n"))
                    print(f"Presupuesto actualizado a: ${presupuesto:.2f}")
                elif respuesta_conf == '2':
                    lectura = float(input("Establecer su lectura actual (kWh):\n"))
                elif respuesta_conf == '3':
                    break
                else:
                    print("Opcion invalida")

        elif respuesta == '5':
            print("------------ Precios por kWh ------------")
            print(f"Básico: 0-300 kWh, ${precio_basico}")
            print(f"Intermedio Bajo: 301-1200 kWh, ${precio_intermedio_bajo}")
            print(f"Intermedio Alto: 1201-2500 kWh, ${precio_intermedio_alto}")
            print(f"Excedente: 2501 kWh en adelante, ${precio_excedente}")
            print("")

        elif respuesta == '6':
            break

        else:
            print("Opcion no válida")

if __name__ == '__main__':
    main()