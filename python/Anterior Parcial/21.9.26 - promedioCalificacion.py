def promedio_calificacion():
    calf_one = float(input("Calificación del primer parcial: "))
    calf_two = float(input("Calificación del segundo parcial: "))
    calf_three = float(input("Calificación del tercer parcial: "))
    
    total = (calf_one + calf_two + calf_three) / 3
    print(f"Tu promedio es: {total:.2f}")

promedio_calificacion()