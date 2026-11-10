def promedio_calificacion():
    calf_one = float(input("Calificación del primer parcial: "))
    if calf_one < 5:
        calf_one = 5

    calf_two = float(input("Calificación del segundo parcial: "))
    if calf_two < 5:
        calf_two = 5

    calf_three = float(input("Calificación del tercer parcial: "))
    if calf_three < 5:
        calf_three = 5

    total = (calf_one + calf_two + calf_three) / 3

    if total < 6:
        print(f"Calificacion: NA con promedio de {total:.2f}")
    elif 6 <= total < 8:
        print(f"Calificacion: S con promedio de {total:.2f}")
    elif 8 <= total <= 9:
        print(f"Calificacion: B con promedio de {total:.2f}")
    else:
        print(f"Calificacion: E con promedio de {total:.2f}")

promedio_calificacion()