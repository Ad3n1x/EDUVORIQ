import mysql.connector as sql

conn = sql.connect(
    host="localhost",
    user="root",
    password="",
    database="hybrid_db"
)

mycursor = conn.cursor(dictionary=True)
conn.autocommit = True

def connect():
    return conn