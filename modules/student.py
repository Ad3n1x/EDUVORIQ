from database import connect
conn = connect()
class Student():
    def __init__(self):
        self.conn = conn
        self.mycursor = self.conn.mycursor(dictionary = True)

