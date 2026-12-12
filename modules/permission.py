from database import connect


class Permission:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewRoles(self):
        self.mycursor.execute("SELECT * FROM roles ORDER BY role_name")
        return {"status": True, "message": "Roles loaded", "data": self.mycursor.fetchall()}

    def viewPermissions(self):
        self.mycursor.execute("SELECT * FROM permissions ORDER BY permission_name")
        return {"status": True, "message": "Permissions loaded", "data": self.mycursor.fetchall()}

    def viewRolePermissions(self, role_id):
        query = "SELECT p.* FROM role_permissions rp JOIN permissions p ON p.permission_id = rp.permission_id WHERE rp.role_id = %s ORDER BY p.permission_name"
        self.mycursor.execute(query, (role_id,))
        return {"status": True, "message": "Role permissions loaded", "data": self.mycursor.fetchall()}
