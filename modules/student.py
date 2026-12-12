from database import connect


class Student:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewStudents(self):
        self.mycursor.execute("SELECT * FROM students WHERE school_id = %s ORDER BY last_name, first_name", (self.school_id,))
        return {"status": True, "message": "Students loaded", "data": self.mycursor.fetchall()}

    def addStudent(self, admission_number, first_name, last_name, gender=None, date_of_birth=None, email=None, phone=None, address=None):
        try:
            query = "INSERT INTO students (school_id, admission_number, first_name, last_name, gender, date_of_birth, email, phone, address) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            values = (self.school_id, admission_number, first_name, last_name, gender, date_of_birth, email, phone, address)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Student added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def updateStudentStatus(self, student_id, status):
        try:
            self.mycursor.execute("UPDATE students SET status = %s WHERE school_id = %s AND student_id = %s", (status, self.school_id, student_id))
            return {"status": self.mycursor.rowcount > 0, "message": "Student status updated" if self.mycursor.rowcount else "Student not found"}
        except Exception as error:
            return {"status": False, "message": str(error)}
