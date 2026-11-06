import sqlite3

generos = {
    0: "Accion",
    1: "Aventura",
    2: "Metroidvania",
    3: "Peleas",
    4: "RPG",
    5: "Sandbox",
    6: "Supervivencia"
}

def menu():
    x = True
    while x:
        user_answer = int(input("\n== Catalogo de Videojuegos ==\n\n[0] Tú y tus favoritos\n[1] Ver todos los videojuegos\n[2] Ver videojuegos con desarrolladora\n[3] Agregar videojuego a favoritos\n[4] Eliminar videojuego de favoritos\n[5] Cerrar sesion\n\n"))
        match user_answer:
            case 0:
                consultarse()
            case 1:
                consultarTodos()
            case 2:
                consultarConDesarrolladora()
            case 3:
                agregarFavorito()
            case 4:
                eliminarFavorito()
            case 5:
                print("\n== Cerrando sesion ==\n")
                x = False
            case _:
                print("\nOpcion Invalida\n")

def menuAdmin():
    x = True
    while x:
        user_answer = int(input("\n== Catalogo de Videojuegos ==\n\n[0] Tú y tus favoritos\n[1] Ver todos los videojuegos\n[2] Ver videojuegos con desarrolladora\n[3] Agregar videojuego a favoritos\n[4] Eliminar videojuego de favoritos\n\n== Menu Administrativo ==\n\n[5] Registrar videojuego\n[6] Actualizar videojuego\n[7] Eliminar videojuego\n[8] Registrar nuevo usuario\n[9] Registrar nuevo administrador\n[10] Cerrar sesion\n\n"))
        match user_answer:
            case 0:
                consultarse()
            case 1:
                consultarTodos()
            case 2:
                consultarConDesarrolladora()
            case 3:
                agregarFavorito()
            case 4:
                eliminarFavorito()
            case 5:
                registroJuego()
            case 6:
                actualizarMenu()
            case 7:
                eliminarJuego()
            case 8:
                registroUsuario()
            case 9:
                registroAdmin()
            case 10:
                print("\n== Cerrando sesion ==\n")
                x = False
            case _:
                print("\nOpcion Invalida\n")


## Consultas ##

def consultarTodos():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT id, titulo, genero, precio, calificacion FROM videojuegos;
    ''')
    rows = commands.fetchall()
    if len(rows) != 0:
        print("\n=== Todos los videojuegos ===\n")
        for id_juego, titulo, genero, precio, calificacion in rows:
            print(f"ID: {id_juego}\nTitulo: {titulo}\nGenero: {genero}\nPrecio: ${precio}\nCalificacion: {calificacion}\n")
    else:
        print("\n=== No hay ningun videojuego registrado ===\n")
    connection.close()


def consultarConDesarrolladora():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT videojuegos.id, videojuegos.titulo, videojuegos.genero, videojuegos.precio, videojuegos.calificacion, desarrolladoras.nombre, desarrolladoras.pais
        FROM videojuegos
        INNER JOIN desarrolladoras ON videojuegos.id_desarrolladora = desarrolladoras.id;
    ''')
    rows = commands.fetchall()
    if len(rows) != 0:
        print("\n=== Videojuegos ===\n")
        for id_juego, titulo, genero, precio, calificacion, dev_nombre, dev_pais in rows:
            print(f"ID: {id_juego}\nTitulo: {titulo}\nGenero: {genero}\nPrecio: ${precio}\nCalificacion: {calificacion}\nDesarrolladora: {dev_nombre}\n")
    else:
        print("\n=== No hay registros para mostrar ===\n")
    connection.close()


def mostrarDesarrolladoras():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''
        SELECT id, nombre FROM desarrolladoras;
    ''')
    rows = commands.fetchall()
    print("\n== Desarrolladoras disponibles ==\n")
    for id_dev, nombre in rows:
        print(f"[{id_dev}] {nombre}")
    connection.close()


## Admin ##

def registroJuego():
    print("\n== Ingresar un nuevo videojuego ==\n")
    titulo = input("\nIngrese el titulo del videojuego\n\n")
    
    print("\n== Seleccione un genero ==\n")
    for i in range(len(generos)):
        print(f"[{i}] {generos[i]}")
    indice_genero = int(input("\n"))
    genero = generos[indice_genero]
    
    precio = float(input("\nIngrese el precio del videojuego\n\n"))
    calificacion = float(input("\nIngrese la calificacion del videojuego\n\n"))
    
    mostrarDesarrolladoras()
    id_dev = int(input("\nIngrese el ID de la desarrolladora\n\n"))

    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''
        INSERT INTO videojuegos (titulo, genero, precio, calificacion, id_desarrolladora) 
        VALUES (?, ?, ?, ?, ?)
    ''', (titulo, genero, precio, calificacion, id_dev))
    connection.commit()
    print(f"\n== Informacion ingresada ==\n\nTitulo: {titulo}\nGenero: {genero}\nPrecio: ${precio}\nCalificacion: {calificacion}\nID Desarrolladora: {id_dev}\n\n")
    connection.close()


def actualizarMenu():
    print("\n== Actualizar datos de un videojuego ==\n")
    id_juego = int(input("Ingrese el ID del videojuego:\n\n"))

    print("\n¿Que dato deseas actualizar?\n")
    print("[1] Titulo")
    print("[2] Genero")
    print("[3] Precio")
    print("[4] Calificacion")
    print("[5] Desarrolladora")
    
    opcion = int(input("\nIngresa una opcion:\n\n"))
    
    match opcion:
        case 1:
            columna = "titulo"
            nuevo_valor = input("\nIngrese el nuevo titulo:\n\n")
        case 2:
            columna = "genero"
            print("\n== Seleccione el nuevo genero ==\n")
            for i in range(len(generos)):
                print(f"[{i}] {generos[i]}")
            indice_genero = int(input("\n"))
            nuevo_valor = generos[indice_genero]
        case 3:
            columna = "precio"
            nuevo_valor = float(input("\nIngrese el nuevo precio:\n\n"))
        case 4:
            columna = "calificacion"
            nuevo_valor = float(input("\nIngrese la nueva calificacion:\n\n"))
        case 5:
            columna = "id_desarrolladora"
            mostrarDesarrolladoras()
            nuevo_valor = int(input("\nIngrese el nuevo ID de la desarrolladora:\n\n"))
        case _:
            print("\nOpcion invalida.\n")
            return
            
    actualizarJuego(id_juego, columna, nuevo_valor)


def actualizarJuego(id_juego, columna, nuevo_valor):
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()

    query = f"UPDATE videojuegos SET {columna} = ? WHERE id = ?;"
    commands.execute(query, (nuevo_valor, id_juego))
    
    if commands.rowcount == 0:
        print("\n= No se encontro el videojuego =\n")
    else:
        connection.commit()
        print(f"\n= {columna.capitalize()} actualizado con exito =\n")

    connection.close()


def eliminarJuego():
    print("\n== Eliminar un videojuego ==\n")
    x = int(input("Ingrese el identificador del videojuego\n\n"))
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute("DELETE FROM videojuegos WHERE id = ?;", (x,))
    
    if commands.rowcount == 0:
        print("\n= No se encontro el videojuego =\n")
    else:
        connection.commit()
        print("\n= Videojuego eliminado =\n")
    connection.close()

def registroAdmin():
    print("\n== Ingresar un nuevo administrador ==\n\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    name = input("\nIngrese el nombre del administrador\n\n")
    correo = input("\nIngrese el correo o usuario de acceso\n\n")
    password = input("\nIngrese la contraseña del administrador\n\n")
    try:
        commands.execute('''
            INSERT INTO administradores (nombre, email, password) 
            VALUES (?, ?, ?)
        ''', (name, correo, password))
    except sqlite3.IntegrityError:
        print("El correo o usuario no puede repetirse")
    else:
        connection.commit()
        print(f"\n== Informacion ingresada ==\n\nAdministrador: {name}\nEmail/Usuario: {correo}\nContraseña: {password}\n\n")
    connection.close()

def registroUsuario():
    print("\n== Ingresar un nuevo usuario ==\n\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    name = input("\nIngrese el nombre del usuario\n\n")
    correo = input("\nIngrese el correo o usuario de acceso\n\n")
    password = input("\nIngrese la contraseña del usuario\n\n")
    try:
        commands.execute('''
            INSERT INTO usuarios (nombre, email, password) 
            VALUES (?, ?, ?)
        ''', (name, correo, password))
    except sqlite3.IntegrityError:
        print("El correo o usuario no puede repetirse")
    else:
        connection.commit()
        print(f"\n== Informacion ingresada ==\n\nNombre: {name}\nEmail/Usuario: {correo}\nContraseña: {password}\n\n")
    connection.close()


def registroAdmin():
    print("\n== Ingresar un nuevo administrador ==\n\n")
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    name = input("\nIngrese el nombre del administrador\n\n")
    correo = input("\nIngrese el correo o usuario de acceso\n\n")
    password = input("\nIngrese la contraseña del administrador\n\n")
    try:
        commands.execute('''
            INSERT INTO administradores (nombre, email, password) 
            VALUES (?, ?, ?)
        ''', (name, correo, password))
    except sqlite3.IntegrityError:
        print("El correo o usuario no puede repetirse")
    else:
        connection.commit()
        print(f"\n== Informacion ingresada ==\n\nAdministrador: {name}\nEmail/Usuario: {correo}\nContraseña: {password}\n\n")
    connection.close()

## Usuarios ##

def consultarse():
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''SELECT id, nombre, email FROM usuarios WHERE email = ? AND password = ?;''', (email, passw))
    rows = commands.fetchall()
    if len(rows) != 0:
        for id_user, name, correo in rows:
            print(f"\n=== Datos del usuario {name} ===\n")
            print(f"ID: {id_user}\nUsuario: {name}\nCorreo: {correo}\n")
            
            commands.execute('''
                SELECT favoritos.id, videojuegos.titulo, videojuegos.genero
                FROM favoritos
                INNER JOIN videojuegos ON favoritos.id_videojuego = videojuegos.id
                WHERE favoritos.id_usuario = ?;
            ''', (id_user,))
            favs = commands.fetchall()
            print("=== Tus videojuegos favoritos ===\n")
            if len(favs) != 0:
                for id_fav, titulo, genero in favs:
                    print(f"ID Favorito: [{id_fav}] - {titulo} ({genero})")
            else:
                print("No tienes videojuegos en favoritos.")
    else:
        commands.execute('''SELECT id, nombre, email FROM administradores WHERE email = ? AND password = ?;''', (email, passw))
        rows_admin = commands.fetchall()
        if len(rows_admin) != 0:
            for id_admin, name, correo in rows_admin:
                print(f"\n=== Datos del administrador {name} ===\n")
                print(f"ID: {id_admin}\nAdministrador: {name}\nCorreo: {correo}\n")
                
                commands.execute('''
                    SELECT favoritos.id, videojuegos.titulo, videojuegos.genero
                    FROM favoritos
                    INNER JOIN videojuegos ON favoritos.id_videojuego = videojuegos.id
                    WHERE favoritos.id_admin = ?;
                ''', (id_admin,))
                favs = commands.fetchall()
                print("=== Tus videojuegos favoritos ===\n")
                if len(favs) != 0:
                    for id_fav, titulo, genero in favs:
                        print(f"ID Favorito: [{id_fav}] - {titulo} ({genero})")
                else:
                    print("No tienes videojuegos en favoritos.")
        else:
            print("\n=== Error: datos no encontrados ===\n")
    connection.close()


def agregarFavorito():
    consultarTodos()
    id_juego = int(input("\nIngrese el ID del videojuego que desea agregar a favoritos\n\n"))
    
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute('''SELECT id FROM usuarios WHERE email = ? AND password = ?;''', (email, passw))
    row = commands.fetchone()
    
    if row != None:
        id_user = row[0]
        commands.execute('''
            INSERT INTO favoritos (id_usuario, id_videojuego) 
            VALUES (?, ?)
        ''', (id_user, id_juego))
        connection.commit()
        print("\n= Videojuego agregado a favoritos =\n")
    else:
        commands.execute('''SELECT id FROM administradores WHERE email = ? AND password = ?;''', (email, passw))
        row_admin = commands.fetchone()
        if row_admin != None:
            id_admin = row_admin[0]
            commands.execute('''
                INSERT INTO favoritos (id_admin, id_videojuego) 
                VALUES (?, ?)
            ''', (id_admin, id_juego))
            connection.commit()
            print("\n= Videojuego agregado a favoritos =\n")
        else:
            print("\n= Error: No se encontro la cuenta activa =\n")
    connection.close()


def eliminarFavorito():
    consultarse()
    x = int(input("\nIngrese el ID Favorito que desea eliminar de su lista\n\n"))
    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()
    commands.execute("DELETE FROM favoritos WHERE id = ?;", (x,))
    
    if commands.rowcount == 0:
        print("\n= No se encontro el registro en favoritos =\n")
    else:
        connection.commit()
        print("\n= Eliminado de favoritos =\n")
    connection.close()
    
## Main ##

x = True
while x:
    email = input("\n== Ingresa tu correo electronico ==\n\n")
    passw = input("\n== Ingresa tu contraseña ==\n\n")

    connection = sqlite3.connect('C:/Users/kemus/Documents/repositorios git/TestPage/python/Proyecto juegos/videojuegos.db')
    commands = connection.cursor()

    commands.execute('''
        SELECT EXISTS(
            SELECT 1 FROM usuarios WHERE email = ? AND password = ?
        )
    ''', (email, passw))    
    connection.commit()
    booleanUser = commands.fetchone()[0]

    commands.execute('''
        SELECT EXISTS(
            SELECT 1 FROM administradores WHERE email = ? AND password = ?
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
        connection.close()
        print("\n=== El correo o la contraseña no son correctos ===\n")