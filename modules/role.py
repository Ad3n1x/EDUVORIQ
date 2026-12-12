from database import connect
from modules.permission import Permission


class Role:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.session = session
        self.school_id = session["school"]["school_id"]
        self.permission = Permission(session)

    def viewRoles(self):
        if not self.permission.isSchoolAdmin():
            return {"status": False, "message": "Only an Administrator or Principal can view roles"}
        self.mycursor.execute("SELECT * FROM roles ORDER BY role_name")
        return {"status": True, "message": "Roles loaded", "data": self.mycursor.fetchall()}

    def assignRole(self, school_user_id, role_id):
        try:
            if not self.permission.isSchoolAdmin():
                return {"status": False, "message": "Only an Administrator or Principal can assign roles"}

            query = "SELECT * FROM school_users WHERE school_id = %s AND school_user_id = %s"
            self.mycursor.execute(query, (self.school_id, school_user_id))
            school_user = self.mycursor.fetchone()
            if school_user is None:
                return {"status": False, "message": "School user not found"}

            query = "SELECT * FROM roles WHERE role_id = %s"
            self.mycursor.execute(query, (role_id,))
            role = self.mycursor.fetchone()
            if role is None:
                return {"status": False, "message": "Role not found"}

            query = "INSERT INTO user_roles (school_id, school_user_id, role_id, assigned_by_school_user_id) VALUES (%s, %s, %s, %s)"
            values = (
                self.school_id,
                school_user_id,
                role_id,
                self.session["school_users"]["school_user_id"]
            )
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Role assigned successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def removeRole(self, school_user_id, role_id):
        try:
            if not self.permission.isSchoolAdmin():
                return {"status": False, "message": "Only an Administrator or Principal can remove roles"}

            query = "SELECT * FROM school_users WHERE school_id = %s AND school_user_id = %s"
            self.mycursor.execute(query, (self.school_id, school_user_id))
            school_user = self.mycursor.fetchone()
            if school_user is None:
                return {"status": False, "message": "School user not found"}

            query = "SELECT * FROM roles WHERE role_id = %s"
            self.mycursor.execute(query, (role_id,))
            role = self.mycursor.fetchone()
            if role is None:
                return {"status": False, "message": "Role not found"}

            query = "DELETE FROM user_roles WHERE school_id = %s AND school_user_id = %s AND role_id = %s"
            self.mycursor.execute(query, (self.school_id, school_user_id, role_id))
            if self.mycursor.rowcount > 0:
                return {"status": True, "message": "Role removed successfully"}
            return {"status": False, "message": "Role assignment not found"}
        except Exception as error:
            return {"status": False, "message": str(error)}
