from database import connect
conn = connect()

class Subject:
    def __init__(self, session):
        self.conn = conn
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewSubjects(self):
        self.mycursor.execute("SELECT * FROM subjects WHERE school_id = %s ORDER BY subject_name", (self.school_id,))
        return {"status": True, "message": "Subjects loaded", "data": self.mycursor.fetchall()}

    def addSubject(self, name, code, description=None):
        try:
            query = "INSERT INTO subjects (school_id, subject_name, subject_code, description) VALUES (%s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, name, code, description))
            return {"status": True, "message": "Subject added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
