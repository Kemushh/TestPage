import sqlite3

def consultarTodos():
    connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT nombre, promedio, carrera FROM usuarios;
    ''')
    rows = commands.fetchall()
    for name, promedio, carrera in rows:
        print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")

def consultaFiltrada():
    user_answer = int(input("\n[1] \n[2] Alumnos por filtros\n"))
    match user_answer:
        case 1:
            

x = True
while x:
    user_answer = int(input("== Administrador Escolar ==\n[1] Ver todos los alumnos\n[2] Alumnos por filtros\n"))
    match user_answer:
        case 1: 
            consultarTodos()
        case 2:
            consultaFiltrada()
        case _:
            print("\nOpcion Invalida\n")