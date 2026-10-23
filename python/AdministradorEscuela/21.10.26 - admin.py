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
            filtroMayorQue(prom)
        case 4:
            filtroCarreraMenu()
            
def filtroComparacion(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio = ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != 0:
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
    if commands.fetchall() != 0:
        print(f"\n=== Alumnos con promedio mayor {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio mayor a {prom} ===\n")

def filtroMenorQue(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio < ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != 0:
        print(f"\n=== Alumnos con promedio mayor {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio mayor a {prom} ===\n")

def filtroCarreraMenu():
    carreras = {
        1: "Administración y Dirección Estratégica",
        2: "Arquitectura de Interiores",
        3: "Ciencias de Datos para Negocios (Big Data)",
        4: "Ciencias de la Educación",
        5: "Ciencias del Deporte",
        6: "Contaduría y Finanzas",
        7: "Derecho",
        8: "Diseño y Comunicación Gráfica",
        9: "Gastronomía",
        10: "Ingeniería en Sistemas y Tecnologías de la Información",
        11: "Mercadotecnia y Publicidad",
        12: "Psicopedagogía",
        13: "Turismo"
    }

    x = True
    while x:
        try:
            prom = int(input(menu))
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            return
                

def filtroCarrera(prom):
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE carrera = ?;''', (prom,))
    rows = commands.fetchall()
    if commands.fetchall() != 0:
        print(f"\n=== Alumnos con promedio mayor {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio mayor a {prom} ===\n")

x = True
while x:
    user_answer = int(input("== Administrador Escolar ==\n\n[1] Ver todos los alumnos\n[2] Alumnos por filtros\n"))
    match user_answer:
        case 1: 
            consultarTodos()
        case 2:
            consultaFiltrada()
        
        case _:
            print("\nOpcion Invalida\n")