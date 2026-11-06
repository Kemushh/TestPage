def calcular_calificacion():
    print("------------ Evaluación Ordinaria ------------")
    total_clases = int(input("Ingrese el total de clases del curso: "))
    asistencias = int(input("Ingrese la cantidad de asistencias del alumno: "))
    
    porcentaje_asistencia = (asistencias / total_clases) * 100
    
    if porcentaje_asistencia < 80:
        print("\n--- Resultados ---")
        print(f"Asistencia de {porcentaje_asistencia:.1f}%: extraordinario por faltas")
    else:
        p1 = float(input("Ingrese la calificación del parcial 1: "))
        p2 = float(input("Ingrese la calificación del parcial 2: "))
        examen_final = float(input("Ingrese la calificación del examen final: "))
        
        promedio = (p1 * 0.30) + (p2 * 0.30) + (examen_final * 0.40)
        calificacion = round(promedio, 1)
        
        print("\n--- Resultados ---")
        if calificacion >= 6.0:
            if calificacion >= 9.5:
                print(f"Asistencia {porcentaje_asistencia:.1f}% | Calificación {calificacion:.1f}: aprobado y candidato a reconocimiento")
            else:
                print(f"Asistencia {porcentaje_asistencia:.1f}% | Calificación {calificacion:.1f}: aprobado")
        elif calificacion >= 5.0:
            falta = 6.0 - calificacion
            print(f"Calificación {calificacion:.1f}: extraordinario, le faltó {falta:.1f}")
        else:
            print(f"Calificación {calificacion:.1f}: recursa la materia")

calcular_calificacion()