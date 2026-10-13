def main():
    print("==========================================\nCALCULADORA DE OPERACIONES BÁSICAS\n==========================================\n ")
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    suma = num1 + num2
    resta = num1 - num2
    multiplicacion = num1 * num2
    print("\n--- Resultados ---")
    print(f"Suma ({num1} + {num2}): {suma}")
    print(f"Resta ({num1} - {num2}): {resta}")
    print(f"Multiplicación ({num1} * {num2}): {multiplicacion}")
    if num2 != 0:
        division = num1 / num2
        modulo = num1 % num2
        print(f"División ({num1} / {num2}): {division}")
        print(f"Módulo ({num1} % {num2}): {modulo}")
    else:
        print("División: No es posible dividir entre cero.")
        print("Módulo: Indefinido para divisor cero.")
if __name__ == "__main__":
    main()
