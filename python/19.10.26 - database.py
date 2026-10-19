import sqlite3

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')
commands = connection.cursor()

commands.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        carrera TEXT NOT NULL,
        promedio REAL NULL
    )
''')
connection.commit()

commands.execute('''
    INSERT INTO usuarios (nombre, carrera, promedio) 
    VALUES ('Kenneth', 'Ingenieria en sistemas computacionales', 9.5)
''')
connection.commit()

connection.close()