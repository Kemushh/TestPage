def reparto_utilidades():
    salario = float(input("Ingrese el salario mensual del trabajador: "))
    antiguedad = float(input("Ingrese la antigüedad del trabajador en años: "))
    utilidad = 0.0

    if antiguedad < 1:
        utilidad = salario * 0.05
    elif 1 <= antiguedad < 2:
        utilidad = salario * 0.07
    elif 2 <= antiguedad < 5:
        utilidad = salario * 0.10
    elif 5 <= antiguedad < 10:
        utilidad = salario * 0.15
    else:
        utilidad = salario * 0.20

    print(f"La utilidad asignada es de: ${utilidad:.2f}")

reparto_utilidades()