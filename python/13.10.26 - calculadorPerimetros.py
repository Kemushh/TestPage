import math



def calculador_perimetros():
    conditional = False
    
    while not conditional:
        print("Seleccione una figura para calcular su perimetro")
        print("[1] Cuadrado [2] Triangulo [3] Circulo")
        x = input("Opción: ")

        if x == '1':
            conditional = True
            lado = float(input("Ingrese la medida en cm de un lado del cuadrado: "))
            total = lado * 4
            print(f"El perimetro de tu cuadrado es {total:.2f} en cm")
            
        elif x == '2':
            conditional = True
            lado = float(input("Ingrese la medida en cm de un lado del triangulo: "))
            total = lado * 3
            print(f"El perimetro de tu triangulo es {total:.2f} en cm")
            
        elif x == '3':
            conditional = True
            lado = float(input("Ingrese la medida en cm del radio del circulo: "))
            total = (2 * math.pi) * lado
            print(f"El perimetro de tu circulo es {total:.2f} en cm")
            
        else:
            print("Esta opcion es invalida")

calculador_perimetros()