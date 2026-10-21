import sqlite3

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')

commands = connection.cursor()

commands.execute("UPDATE usuarios SET promedio = ? WHERE id = ?;", (8.4, 1))

if commands.rowcount == 0:
    print("No se encontro")
else:
    print("Alumno actualizado")
    connection.commit()
