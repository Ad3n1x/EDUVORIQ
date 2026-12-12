from database import connect


class ClassManagement:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewClasses(self):
        self.mycursor.execute("SELECT * FROM classes WHERE school_id = %s ORDER BY class_name", (self.school_id,))
        return {"status": True, "message": "Classes loaded", "data": self.mycursor.fetchall()}

    def addClass(self, name, code, description=None, capacity=None):
        try:
            query = "INSERT INTO classes (school_id, class_name, class_code, description, capacity) VALUES (%s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, name, code, description, capacity))
            return {"status": True, "message": "Class created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def updateClassStatus(self, class_id, status):
        try:
            self.mycursor.execute("UPDATE classes SET status = %s WHERE school_id = %s AND class_id = %s", (status, self.school_id, class_id))
            return {"status": self.mycursor.rowcount > 0, "message": "Class updated" if self.mycursor.rowcount else "Class not found"}
        except Exception as error:
            return {"status": False, "message": str(error)}
