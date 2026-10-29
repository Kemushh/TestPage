import sqlite3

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

def menu():
    x = True
    while x:
        user_answer = int(input("\n== Campus Escolar ==\n\n[0] Tú\n[1] Ver todos los alumnos\n[2] Alumnos por filtros\n[3] Mejores estudiantes\n[4] Estudiantes registrados\n[5] Promedio por grupo\n\n"))
        match user_answer:
            case 0:
                consultarse()
            case 1: 
                consultarTodos()
            case 2:
                consultaFiltrada()
            case 3:
                mejoresEstudiantes()
            case 4:
                cantidadEstudiantes()
            case 5:
                promedioGeneralMenu()
            case _:
                print("\nOpcion Invalida\n")

def menuAdmin():
    x = True
    while x:
        user_answer = int(input("\n== Campus Escolar ==\n\n[0] Tú\n[1] Ver todos los alumnos\n[2] Alumnos por filtros\n[3] Mejores estudiantes\n[4] Estudiantes registrados\n[5] Promedio por grupo\n\n== Menu Administrativo ==\n\n[6] Registrar\n[7] Eliminar\n[8] Actualizar\n\n"))
        match user_answer:
            case 0:
                consultarse()
            case 1: 
                consultarTodos()
            case 2:
                consultaFiltrada()
            case 3:
                mejoresEstudiantes()
            case 4:
                cantidadEstudiantes()
            case 5:
                promedioGeneralMenu() 
            case 6:
                registroAlumno()
            case 7:
                eliminarAlumno()
            case 8:
                actualizarMenu()
            case _:
                print("\nOpcion Invalida\n")

## Campus general ## 

def consultarTodos():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT nombre, promedio, carrera FROM usuarios;
    ''')
    rows = commands.fetchall()
    if commands.fetchall() != None:
        print("\n=== Todos los alumnos ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print("\n=== No hay ningún estudiante ===\n")
    connection.close()
    
        

def consultaFiltrada():
    print("\n== Filtrado de estudiantes ==\n")
    user_answer = int(input("[1] Promedio \n[2] Mayor a\n[3] Menor que\n[4] Carrera\n[5] Por Id\n\n"))
    match user_answer:
        case 1:
            prom = float(input("\nIngrese el promedio a filtrar\n\n"))
            filtroComparacion(prom)
        case 2:
            prom = float(input("\nIngrese la cantidad a consultar\n\n"))
            filtroMayorQue(prom)
        case 3:
            prom = float(input("\nIngrese la cantidad a consultar\n\n"))
            filtroMenorQue(prom)
        case 4:
            filtroCarreraMenu()
        case 5:
            prom = int(input("\nIngrese la cantidad a consultar\n\n"))
            filtroId(prom)
        case _:
            print("Opcion invalida")
            
def filtroComparacion(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio = ?;''', (prom,))
    rows = commands.fetchall()
    if len(rows) != 0:
        print(f"\n=== Alumnos por promedio de {prom} ===\n\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio de {prom} ===\n")
    connection.close()
    

def filtroMayorQue(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio > ?;''', (prom,))
    rows = commands.fetchall()
    if len(rows) != 0:
        print(f"\n=== Alumnos con promedio mayor a {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio mayor a {prom} ===\n")
    connection.close()
    

def filtroMenorQue(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE promedio < ?;''', (prom,))
    rows = commands.fetchall()
    if len(rows) != 0:
        print(f"\n=== Alumnos con promedio menor a {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio menor a {prom} ===\n")
    connection.close()
    

def filtroCarreraMenu():
    x = True
    while x:
        print("\n== Seleccione una carrera ==\n")
        for i in range(len(carreras)):
            print(f"[{i}] {carreras[i]}")
        try:
            prom = int(input("\n"))
            x = False
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            return
        filtroCarrera(prom)



def filtroCarrera(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE carrera = ?;''', (carreras[prom],))
    rows = commands.fetchall()
    if len(rows) != 0:
        print(f"\n=== Alumnos en la carrera de {carreras[prom]} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carreras[prom]}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante en la carrera de {carreras[prom]} ===\n")
    connection.close()
    
def filtroId(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre, promedio, carrera FROM usuarios WHERE id = ?;''', (prom,))
    rows = commands.fetchall()
    if len(rows) != 0:
        print(f"\n=== Alumno {prom} ===\n")
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante con un promedio menor a {prom} ===\n")
    connection.close()

def mejoresEstudiantes():
    print("\n== Los mejores tres estudiantes ==\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    id = 0
    commands.execute('''
        SELECT nombre, promedio, carrera FROM usuarios WHERE promedio > 7 ORDER BY promedio DESC LIMIT 3;
    ''')
    rows = commands.fetchall()
    if len(rows) != 0:
        for name, promedio, carrera in rows:
            print(f"Alumno {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== No hay ningún estudiante ===\n")
    connection.close()
        

def cantidadEstudiantes():
    print("\n== Cantidad de alumnos registrados ==\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT COUNT(*) AS conteo FROM usuarios''')
    rows = commands.fetchall()
    for conteo in rows:
        print(f"Registros: {conteo[0]}\n")
    connection.close()
    

def promedioGeneralMenu():
    x = True
    while x:
        print("\n== Seleccione una carrera ==\n")
        for i in range(len(carreras)):
            print(f"[{i}] {carreras[i]}")
        try:
            prom = int(input("\n"))
            x = False
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            return
        promedioGeneral(prom)
    
def promedioGeneral(prom):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT AVG(promedio) AS promedio_general FROM usuarios WHERE carrera = ?;''', (carreras[prom],))
    rows = commands.fetchall()
    for promedio_general in rows:
        print(f"\nEl promedio general de la carrera {carreras[prom]} es: {promedio_general[0]}\n")
    connection.close()
    

def consultarse():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute('''SELECT nombre AS name, promedio, carrera FROM usuarios WHERE email = ? AND password = ?;''', (email, passw))
    rows = commands.fetchall()
    if len(rows) != 0:
        for name, promedio, carrera in rows:
            print(f"\n=== Datos del alumno {name} ===\n")
            print(f"Alumno: {name}\nCarrera: {carrera}\nPromedio: {promedio}\n")
    else:
        print(f"\n=== Error: datos no encontrados ===\n")
    connection.close()
    



## Admin ##

def registroAlumno():
    print("\n== Ingresar un nuevo alumno ==\n\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    name = input("\nIngrese el nombre del alumno\n\n")
    carrera = input("\nIngrese la carrera del alumno\n\n")
    email = input("\nIngrese el correo del alumno\n\n")
    password = input("\nIngrese la contraseña del alumno\n\n")
    try:
        commands.execute('''
            INSERT INTO usuarios (nombre, carrera, promedio, email, password) 
            VALUES (?, ?, 0, ?, ?)
        ''', (name, carrera, email, password))
    except sqlite3.IntegrityError:
        print("El correo y la contraseña no pueden repetirse")
    else:
        connection.commit()
        print(f"\n== Información ingresada ==\n\nAlumno: {name}\nAsignatura: {carrera}\nEmail: {email}\nContraseña: {password}\n\n")
    connection.close()
    


def eliminarAlumno():
    print("\n== Eliminar un alumno ==\n")
    x = int(input("Ingrese el identificador del alumno\n\n"))
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()
    commands.execute(f"DELETE FROM usuarios WHERE id = ?;", (x,))
    connection.commit()    
    if commands.rowcount == 0:
        print("\n= No se encontro al alumno =\n")
    else:
        print("\n= Alumno eliminado =\n")
    connection.close()

def actualizarMenu():
    print("\n== Actualizar datos de un alumno ==\n")
    id_alumno = int(input("Ingrese el ID del alumno:\n\n"))

    print("\n¿Qué dato deseas actualizar?\n")
    print("[1] Nombre")
    print("[2] Carrera")
    print("[3] Promedio")
    print("[4] Email")
    print("[5] Contraseña")
    
    opcion = int(input("\nIngresa una opción:\n\n"))
    
    match opcion:
        case 1:
            columna = "nombre"
            nuevo_valor = input("\nIngrese el nuevo nombre:\n\n")
        case 2:
            columna = "carrera"
            nuevo_valor = input("\nIngrese la nueva carrera:\n\n")
        case 3:
            columna = "promedio"
            nuevo_valor = float(input("\nIngrese el nuevo promedio:\n\n"))
        case 4:
            columna = "email"
            nuevo_valor = input("\nIngrese el nuevo email:\n\n")
        case 5:
            columna = "password"
            nuevo_valor = input("\nIngrese la nueva contraseña:\n\n")
        case _:
            print("\nOpción inválida.\n")
            return
            
    actualizarAlumno(id_alumno, columna, nuevo_valor)


def actualizarAlumno(id_alumno, columna, nuevo_valor):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
    commands = connection.cursor()

    # Construimos la consulta y ejecutamos
    query = f"UPDATE usuarios SET {columna} = ? WHERE id = ?;"
    commands.execute(query, (nuevo_valor, id_alumno))
    
    if commands.rowcount == 0:
        print("\n= No se encontro al alumno =\n")
    else:
        connection.commit()
        print(f"\n= {columna.capitalize()} actualizado con éxito =\n")

    connection.close()




## Main ##

connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/escuela.db')
commands = connection.cursor()
x = True
while x:
    email = input("\n== Ingresa tu correo electronico ==\n\n")
    passw = input("\n== Ingresa tu contraseña ==\n\n")


    commands.execute('''
        SELECT EXISTS(
            SELECT 1 FROM usuarios WHERE email = ? AND password = ?
        )
    ''', (email, passw))
    connection.commit()
    booleanUser = commands.fetchone()[0]

    commands.execute('''
        SELECT EXISTS(
            SELECT 1 FROM profesores WHERE email = ? AND password = ?
        )
    ''', (email, passw))
        
    connection.commit()
    booleanAdmin = commands.fetchone()[0]

    if booleanUser == 1:
        connection.close()
        menu()

    elif booleanAdmin == 1:
        connection.close()
        menuAdmin()
    else:
        print("\n=== El correo o la contraseña no son correctos=== \n")