import sqlite3

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')

commands = connection.cursor()

id = 0
commands.execute('''
    SELECT * FROM usuarios WHERE promedio > 7 ORDER BY promedio DESC;
''')
rows = commands.fetchall()
for row in rows:
    print(row)

x = input()
commands.execute("DELETE FROM usuarios WHERE id = ?;", (x))

if commands.rowcount == 0:
    print("No se encontro")
else:
    print("Alumno eliminado")
    connection.commit()

id = 0
commands.execute('''
    SELECT * FROM usuarios WHERE promedio > 7 ORDER BY promedio DESC;
''')
rows = commands.fetchall()
for row in rows:
    print(row)