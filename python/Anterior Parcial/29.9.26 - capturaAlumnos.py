def capturar_alumnos():
    x = False
    cantidad_alumno = 0
    suma_promedios = 0.0

    while not x:
        print("[1] Capturar alumnos [2] Promedio total [3] Salir")
        user_answer = input("Opción: ")

        if user_answer == '1':
            cantidad_alumno += 1
            nombre_alumno = input("Ingrese el nombre del alumno: ")
            primer_parcial = float(input("Ingrese la calificación del primer parcial del alumno: "))
            segundo_parcial = float(input("Ingrese la calificación del segundo parcial del alumno: "))
            tercer_parcial = float(input("Ingrese la calificación del tercer parcial del alumno: "))

            promedio_alumno = (primer_parcial + segundo_parcial + tercer_parcial) / 3
            suma_promedios += promedio_alumno

            print(f"El promedio del alumno, {nombre_alumno}, es: {promedio_alumno:.2f}")

        elif user_answer == '2':
            if cantidad_alumno > 0:
                promedio_general = suma_promedios / cantidad_alumno
                print(f"El promedio general de los alumnos es: {promedio_general:.2f}")
            else:
                print("No hay alumnos capturados.")

        elif user_answer == '3':
            print("Saliendo del programa")
            x = True

        else:
            print("Respuesta invalida")

capturar_alumnos()