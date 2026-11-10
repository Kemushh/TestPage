import math

lado_uno = 0
lado_dos = 0
lado_tres = 0

def asignarLado(x):
    match x:
        case 1:
            lado_uno = verificarLado()
        case 2:
            lado_dos = verificarLado()
        case 3:
            lado_tres = verificarLado()

def verificarLado():
    x = float(input("\nIngrese el tamaño en cm\n\n"))
    if x < 1:
        print("\nNúmero invalido\n\n")
        return 0
    else:
        return x

def menu():
    w = False
    print("\n=== Clasificador ===\n\n")
    y = int(input("\n[1] Asignar lado a\n[2] Asignar lado b\n[3]Asignar lado c\n[4] Clasificar\n[5] Perimetro\n[0] Salir\n\n"))
    while w:
        match (y):
            case 1:
                asignarLado(1)
            case 2:
                asignarLado(2)
            case 3:
                asignarLado(3)
            case 4:
                clasificar()
            case : # No esta el 5 xd
                calcPerimetro()
            case 0:
                x = False
            case _:
                print("\nNúmero invalido\n\n")
            case 6:
                calcArea()

def calcPerimetro():
    p = lado_uno + lado_dos + lado_tres
    print(f"\nPerimetro {sf:.2}\n\n") # No llame a la variable p

def calcArea():
    s = (lado_uno + lado_dos + lado_tres)/2
    a = math.sqrt(s(s-lado_uno)(s-lado_dos)(s-lado_tres))
    print(f"\nArea: {af:.2}\n\n") # No llame a la variable a

def clasificar():
    mayor = 0
    total = 0
    if lado_uno > lado_dos and lado_uno > lado_tres:
        mayor = lado_uno
        total = lado_dos + lado_tres
    if lado_dos > lado_uno and lado_dos > lado_tres:
        mayor = lado_dos
        total = lado_tres + lado_uno
    if lado_tres > lado_uno and lado_uno > lado_dos:
        mayor = lado_tres
        total = lado_uno + lado_dos

    if total < mayor:
        print("\nTriangulo degenerado\n\n")

    if lado_uno == lado_dos and lado_uno == lado_tres:
        print("\nTriangulo equilatero\n\n")
    if lado_dos == lado_uno and lado_dos == lado_tres:
        print("\nTriangulo equilatero\n\n")
    if lado_tres == lado_uno and lado_tres == lado_dos:
        print("\nTriangulo equilatero\n\n")

    if lado_uno != lado_dos and lado_uno != lado_dos # No tiene :