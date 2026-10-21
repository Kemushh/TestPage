import sqlite3

connection = sqlite3.connect('C:/Users/kemus/Git/TestPage/python/AlbionOnline/AlbionOnline.db')
commands = connection.cursor()

commands.execute('''
    CREATE TABLE inventory-items (
        inventory_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
        inventory_owner INTEGER NOT NULL,
        inventory_content INT NULL,
        FOREIGN KEY (inventory_owner) REFERENCES users(user_id)
    )
''')
connection.commit()

connection.close()