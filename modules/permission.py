from database import connect


class Permission:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.session = session
        self.school_id = session["school"]["school_id"]

    def isSchoolAdmin(self):
        role_code = self.session["active_role"]["role_code"]
        if role_code == "admin" or role_code == "principal":
            return True
        return False

    def hasPermission(self, permission_code):
        role_id = self.session["active_role"]["role_id"]

        query = "SELECT * FROM role_permissions WHERE role_id = %s"
        self.mycursor.execute(query, (role_id,))
        role_permissions = self.mycursor.fetchall()

        for role_permission in role_permissions:
            query = "SELECT * FROM permissions WHERE permission_id = %s"
            self.mycursor.execute(query, (role_permission["permission_id"],))
            permission = self.mycursor.fetchone()

            if permission:
                if permission["permission_code"] == permission_code:
                    return True

        return False

    def hasAnyPermission(self, permission_codes):
        for permission_code in permission_codes:
            if self.hasPermission(permission_code):
                return True
        return False

    def viewRoles(self):
        if not self.isSchoolAdmin():
            return {"status": False, "message": "Only an Administrator or Principal can view role management"}
        self.mycursor.execute("SELECT * FROM roles ORDER BY role_name")
        return {"status": True, "message": "Roles loaded", "data": self.mycursor.fetchall()}

    def viewPermissions(self):
        if not self.isSchoolAdmin():
            return {"status": False, "message": "Only an Administrator or Principal can view permissions"}
        self.mycursor.execute("SELECT * FROM permissions ORDER BY permission_name")
        return {"status": True, "message": "Permissions loaded", "data": self.mycursor.fetchall()}

    def viewRolePermissions(self, role_id):
        if not self.isSchoolAdmin():
            return {"status": False, "message": "Only an Administrator or Principal can view role permissions"}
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
