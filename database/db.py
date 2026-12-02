import mysql.connector as sql

conn = sql.connect(
    host="localhost",
    user="root",
    password="",
    database="hybrid_db",
    autocommit = True
)

mycursor = conn.cursor(dictionary=True)

def connect():
    return conn
