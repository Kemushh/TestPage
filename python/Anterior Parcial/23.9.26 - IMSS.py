def imss():
    usuario_edad = float(input("Ingrese su edad: "))
    usuario_trabajo = float(input("Ingrese los años que estuvo trabajando: "))

    if usuario_edad > 59 and usuario_trabajo < 26:
        print("Usted puede jubilarse por edad.")
    elif usuario_edad < 60 and usuario_trabajo > 24:
        print("Usted puede jubilarse por antigüedad joven.")
    elif usuario_edad > 59 and usuario_trabajo > 24:
        print("Usted puede jubilarse por antigüedad adulta.")
    else:
        print("No se puede jubilar.")

imss()