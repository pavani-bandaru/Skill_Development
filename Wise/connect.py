import sqlite3

# Designing window for registration
con = sqlite3.connect("xyz.db")
cursor = con.cursor()
cursor.execute(create table if not exists user_data(id integer primary key , text))
 