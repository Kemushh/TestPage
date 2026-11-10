def main():
    total_clases = int(input("------------ Examenes ------------\n\nIngrese el total de clases del curso\n\n"))
    asistencias = int(input("\nIngrese la cantidad de asistencias del alumno\n\n"))
    
    porcentaje_asistencia = (asistencias / total_clases) * 100
    
    if porcentaje_asistencia < 80:
        print(f"\n--- Resultados ---\n\nAsistencia de {porcentaje_asistencia:.1f}%, extraordinario por faltas")
    else:
        
        p1 = float(input("\nIngrese la calificación del parcial 1\n\n"))
        p2 = float(input("\nIngrese la calificación del parcial 2\n\n"))
        examen_final = float(input("\nIngrese la calificación del examen final\n\n"))
        
        promedio = (p1 * 0.30) + (p2 * 0.30) + (examen_final * 0.40)
        calificacion = round(promedio, 1)
        
        print("\n--- Resultados ---")
        if calificacion >= 6.0:
            if calificacion >= 9.5:
                print(f"Asistencia {porcentaje_asistencia:.1f}%\nCalificación {calificacion:.1f}\naprobado y candidato a reconocimiento")
            else:
                print(f"Asistencia {porcentaje_asistencia:.1f}%\nCalificación {calificacion:.1f}\naprobado")
        elif calificacion >= 5.0:
            falta = 6.0 - calificacion
            print(f"Calificación {calificacion:.1f}\nSe va aextraordinario\nle faltó {falta:.1f}")
        else:
            print(f"Calificación {calificacion:.1f}\nReprobado")

main()