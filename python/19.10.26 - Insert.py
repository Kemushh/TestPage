import sqlite3

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')

commands = connection.cursor()


commands.execute('''
    INSERT INTO usuarios (nombre, carrera, promedio) VALUES ('Gerardo', 'Contabilidad', 7),
    ('Emiliano', 'Ingenieria en sistemas computacionales', 10),
    ('Esteban', 'Diseño Gráfico', 9),
    ('Chefsito', 'Chef xd', 10)
''')

connection.commit()

connection.close()
