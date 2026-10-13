def ganancia():
    x = False
    ganancia_total = 0.0

    while not x:
        print("[1] Ingresar comprador [2] Ganancia total [3] Salir")
        user_answer = input("Opción: ")

        if user_answer == '1':
            nombre_cliente = input("Ingrese el nombre del cliente: ")
            monto_cliente = float(input("Ingrese el consumo del cliente: "))

            if monto_cliente > 1000:
                monto_cliente -= (monto_cliente * 0.1)
                print(f"Aplicando descuento del 10% al cliente, monto total: ${monto_cliente:.2f}")
            else:
                print("El cliente no cumple con el requisito para aplicar el descuento")

            ganancia_total += monto_cliente

        elif user_answer == '2':
            print(f"La ganancia total: ${ganancia_total:.2f}")

        elif user_answer == '3':
            print("Saliendo del programa")
            x = True

        else:
            print("Respuesta invalida")

ganancia()