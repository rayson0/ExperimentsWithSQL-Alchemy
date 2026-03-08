import os
import psycopg2

conn = psycopg2.connect(
        host="localhost",
        database="postgres",
        user='postgres',
        password='123')

cur = conn.cursor()

cur.execute('DROP TABLE IF EXISTS users;')
cur.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY,
             login VARCHAR(150) NOT NULL,
             age INTEGER NOT NULL,
             about_me TEXT NOT NULL);'''
             )