from database import connect


class Parent:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewParents(self):
        self.mycursor.execute("SELECT * FROM parents WHERE school_id = %s ORDER BY first_name", (self.school_id,))
        return {"status": True, "message": "Parents loaded", "data": self.mycursor.fetchall()}

    def addParent(self, first_name, last_name, phone, email=None, address=None, occupation=None):
        try:
            query = "INSERT INTO parents (school_id, first_name, last_name, phone, email, address, occupation) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, first_name, last_name, phone, email, address, occupation))
            return {"status": True, "message": "Parent record added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
