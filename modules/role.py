from database import connect


class Role:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewRoles(self):
        self.mycursor.execute("SELECT * FROM roles ORDER BY role_name")
        return {"status": True, "message": "Roles loaded", "data": self.mycursor.fetchall()}

    def assignRole(self, school_user_id, role_id):
        try:
            query = "INSERT INTO user_roles (school_id, school_user_id, role_id) VALUES (%s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, school_user_id, role_id))
            return {"status": True, "message": "Role assigned successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def removeRole(self, school_user_id, role_id):
        self.mycursor.execute("DELETE FROM user_roles WHERE school_id = %s AND school_user_id = %s AND role_id = %s", (self.school_id, school_user_id, role_id))
        return {"status": self.mycursor.rowcount > 0, "message": "Role removed" if self.mycursor.rowcount else "Role assignment not found"}
