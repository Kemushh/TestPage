import random

def tombola_machista():
    user_name = input("Ingrese su nombre de usuario: ")
    genero = input("¿Cual es su género? [H] Hombre [M] Mujer: ").upper()
    user_monto = float(input("Ingrese su monto acumulado del dia: "))

    if genero == 'H':
        if user_monto > 2500:
            input("Meta su mano a la tombola y elija un papelito (Presione Enter para continuar)...")
            ball = random.randint(1, 5)
            print(f"Usted saco el número {ball} de la tombola")

            if ball == 1:
                print(f"Felicidades {user_name} Usted recibira un desodorante")
            elif ball == 2:
                print(f"Felicidades {user_name} Usted recibira un six pack de cerveza")
            elif ball == 3:
                print(f"Felicidades {user_name} Usted recibira un boxer")
            elif ball == 4:
                print(f"Felicidades {user_name} Usted recibira una rasuradora")
            elif ball == 5:
                print(f"Felicidades {user_name} Usted recibira sudadera")
        else:
            print("Usted no califica a la tombola")

    elif genero == 'M':
        if user_monto > 2500:
            input("Meta su mano a la tombola y elija un papelito (Presione Enter para continuar)...")
            ball = random.randint(1, 5)
            print(f"Usted saco el número {ball} de la tombola")

            if ball == 1:
                print(f"Felicidades {user_name} Usted recibira una loción")
            elif ball == 2:
                print(f"Felicidades {user_name} Usted recibira bikini")
            elif ball == 3:
                print(f"Felicidades {user_name} Usted recibira una crema para la cara")
            elif ball == 4:
                print(f"Felicidades {user_name} Usted recibira plancha")
            elif ball == 5:
                print(f"Felicidades {user_name} Usted recibira un barniz de uña")
        else:
            print("Usted no califica a la tombola")
            
    else:
        print("Ingrese un género válido")

tombola_machista()