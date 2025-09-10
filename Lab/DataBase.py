"""
Lucid 0 Day 
Christian DeCoske
07/21/25
This is part of our user_main lab that mimics a small
buiness websites. This is our basic data base to capture the user input from the web.
This is also connected to the usermain by functions. 
"""

import sqlite3
#This will be used as main data base
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comment TEXT NOT NULL
        )
    ''')
conn.commit()
query = "SELECT * FROM users"
cursor.execute(query)
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()

#This starts db in user_main
def setup():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comment TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

#This saves user input from the web in user_main
def save(comment):
    with sqlite3.connect('database.db') as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (comment) VALUES (?)', (comment,))
        conn.commit()

"""
***Future Versions***
1) Add more user inputs
2) Restrict access 
3) Create form of integrity

***Pentest***
1) Can I find the datbase
2) Can I make changes to the data
3) Can I use differnet http request to get data
"""