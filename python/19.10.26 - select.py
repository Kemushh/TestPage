import sqlite3
import math

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/escuela.db')

commands = connection.cursor()

# Consultar todo y registro/orden
id = 0
commands.execute('''
    SELECT * FROM usuarios WHERE promedio > 7 ORDER BY promedio DESC;
''')
rows = commands.fetchall()
for row in rows:
    print(row)

# Solo un registro
id = int(input("Solo un registro\n"))
commands.execute(f'''
    SELECT * FROM usuarios WHERE promedio = {id};
''')
rows = commands.fetchall()
for row in rows:
    print(row)


connection.close()




def mult(x, y):
    return  x * y


print(mult(5, 2))



