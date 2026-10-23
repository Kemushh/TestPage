import sqlite3

def consultarTodos():
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT nombre, promedio, carrera FROM usuarios;
    ''')
    rows = commands.fetchall()
    if commands.fetchall() != 0:
        print("\n=== Todos los alumnos ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print("\n=== No hay ningún estudiante ===\n")
        

def consultaFiltrada():
    print("\n== Filtrado de estudiantes ==\n")
    user_answer = int(input("[1] Promedio \n[2] Mayor a\n[3] Menor que\n[4] Carrera\n"))
    match user_answer:
        case 1:
            prom = int(input("\nIngrese el promedio a filtrar\n"))
            filtroComparacion(prom)
        case 2:
            prom = int(input("\nIngrese la cantidad a consultar\n"))
            filtroMayorQue(prom)
        case 3:
            prom = int(input("\nIngrese la cantidad a consultar\n"))
            filtroMenorQue(prom)
        case 4:
            filtroCarreraMenu()
        case _:
            print("Opcion invalida")
            
def filtroComparacion(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio = ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != None:
        print(f"\n=== Alumnos por promedio de {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio de {prom} ===\n")

def filtroMayorQue(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio > ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != None:
        print(f"\n=== Alumnos con promedio mayor a {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio mayor a {prom} ===\n")

def filtroMenorQue(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio < ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != None:
        print(f"\n=== Alumnos con promedio menor a {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio menor a {prom} ===\n")

def filtroCarreraMenu():
    carreras = {
        0: "Administración y Dirección Estratégica",
        1: "Arquitectura de Interiores",
        2: "Ciencias de Datos para Negocios",
        3: "Ciencias de la Educación",
        4: "Ciencias del Deporte",
        5: "Contaduría y Finanzas",
        6: "Derecho",
        7: "Diseño y Comunicación Gráfica",
        8: "Gastronomía",
        9: "Ingeniería en Sistemas y Tecnologías de la Información",
        10: "Mercadotecnia y Publicidad",
        11: "Psicopedagogía",
        12: "Turismo"
    }

    x = True
    while x:
        print("\n== Seleccione una carrera ==\n")
        for i in range(len(carreras)):
            print(f"[{i}] {carreras[i]}")
        try:
            prom = int(input())
            x = False
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            return
        filtroCarrera(prom, carreras)

def filtroCarrera(prom, carreras):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE carrera = ?;''', (prom,))
    rows = commands.fetchall()
    if rows != None:
        print(f"\n=== Alumnos en la carrera de {carreras[prom]} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carreras}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante en la carrera de {carreras[prom]} ===\n")

def mejoresEstudiantes():
    print("\n== Los mejores tres estudiantes ==")
    

def cantidadEstudiantes():
    print("\n== Cantidad de alumnos registrados ==")
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT COUNT(*) AS conteo FROM usuarios''')
    rows = commands.fetchall()
    for conteo in rows:
        print(f"Registros: {conteo}\n")
    

x = True
while x:
    user_answer = int(input("== Administrador Escolar ==\n\n[1] Ver todos los alumnos\n[2] Alumnos por filtros\n[3] Mejores estudiantes\n[4] Estudiantes registrados\n"))
    match user_answer:
        case 1: 
            consultarTodos()
        case 2:
            consultaFiltrada()
        case 3:
            mejoresEstudiantes()
        case 4:
            cantidadEstudiantes()
        case _:
            print("\nOpcion Invalida\n")