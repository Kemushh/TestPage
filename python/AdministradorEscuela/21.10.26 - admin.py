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
    menu = (
        "Ingrese la carrera a consultar\n"
        "[1] Licenciatura en Administración y Dirección Estratégica\n"
        "[2] Licenciatura en Arquitectura de Interiores\n"
        "[3] Licenciatura en Ciencias de Datos para Negocios (Big Data)\n"
        "[4] Licenciatura en Ciencias de la Educación\n"
        "[5] Licenciatura en Ciencias del Deporte\n"
        "[6] Licenciatura en Contaduría y Finanzas\n"
        "[7] Licenciatura en Derecho\n"
        "[8] Licenciatura en Diseño y Comunicación Gráfica\n"
        "[9] Licenciatura en Gastronomía\n"
        "[10] Licenciatura en Ingeniería en Sistemas y Tecnologías de la Información\n"
        "[11] Licenciatura en Mercadotecnia y Publicidad\n"
        "[12] Licenciatura en Psicopedagogía\n"
        "[13] Licenciatura en Turismo\n"
        
    )

    x = True
    while x:
        try:
            prom = int(input(menu))
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            return

        match prom:
            case 1:
                print("Seleccionó: Administración y Dirección Estratégica")
                x = False
            case 2:
                print("Seleccionó: Arquitectura de Interiores")
                x = False
            case 3:
                print("Seleccionó: Ciencias de Datos para Negocios (Big Data)")
                x = False
            case 4:
                print("Seleccionó: Ciencias de la Educación")
                x = False
            case 5:
                print("Seleccionó: Ciencias del Deporte")
                x = False
            case 6:
                print("Seleccionó: Contaduría y Finanzas")
                x = False
            case 7:
                print("Seleccionó: Derecho")
                x = False
            case 8:
                print("Seleccionó: Diseño y Comunicación Gráfica")
                x = False
            case 9:
                print("Seleccionó: Gastronomía")
                x = False
            case 10:
                print("Seleccionó: Ingeniería en Sistemas y Tecnologías de la Información")
                x = False
            case 11:
                print("Seleccionó: Mercadotecnia y Publicidad")
                x = False
            case 12:
                print("Seleccionó: Psicopedagogía")
                x = False
            case 13:
                print("Seleccionó: Turismo")
                x = False
            case _:
                print("Opción fuera de rango.")
                

def filtroCarrera():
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