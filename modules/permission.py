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
        self.mycursor.execute("SELECT * FROM role_permissions WHERE role_id = %s", (role_id,))
        role_permissions = self.mycursor.fetchall()
        permissions = []
        for role_permission in role_permissions:
            self.mycursor.execute("SELECT * FROM permissions WHERE permission_id = %s", (role_permission["permission_id"],))
            permission = self.mycursor.fetchone()
            if permission:
                permissions.append(permission)
        permissions.sort(key=lambda item: item["permission_name"])
        return {"status": True, "message": "Role permissions loaded", "data": permissions}
