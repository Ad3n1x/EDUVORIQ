from database import connect


class Staff:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewStaff(self):
        self.mycursor.execute("SELECT * FROM staff WHERE school_id = %s ORDER BY last_name, first_name", (self.school_id,))
        return {"status": True, "message": "Staff loaded", "data": self.mycursor.fetchall()}

    def addStaff(self, staff_number, first_name, last_name, email=None, phone=None, department=None, designation=None):
        try:
            query = "INSERT INTO staff (school_id, staff_number, first_name, last_name, email, phone, department, designation) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            values = (self.school_id, staff_number, first_name, last_name, email, phone, department, designation)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Staff member added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
