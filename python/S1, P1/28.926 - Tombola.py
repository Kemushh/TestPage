import random

def tombola():
    user_name = input("Ingrese su nombre de usuario: ")
    user_monto = float(input("Ingrese su monto acumulado del dia: "))

    if user_monto > 1000:
        input("Meta su mano a la tombola y elija un papelito (Presione Enter para continuar)...")
        ball = random.randint(1, 5)
        print(f"Usted saco el número {ball} de la tombola")

        if ball == 1:
            print(f"Felicidades {user_name} Usted recibira un champu Caprese")
        elif ball == 2:
            print(f"Felicidades {user_name} Usted recibira tres jabones Rosa Venus")
        elif ball == 3:
            print(f"Felicidades {user_name} Usted recibira una pasta de dientes Colgate")
        elif ball == 4:
            print(f"Felicidades {user_name} Usted recibira detergente Más Color")
        elif ball == 5:
            print(f"Felicidades {user_name} Usted recibira cereal Zucaritas")
    else:
        print("Usted no califica a la tombola")



tombola()