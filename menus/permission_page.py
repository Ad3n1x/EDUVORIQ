from menus.accessibility_page import accessibility_page
from modules.permission import Permission


class permission_page(accessibility_page):
    def __init__(self, session):
        self.permission = Permission(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== PERMISSIONS ==========\n1. View Roles\n2. View Permissions\n3. View Permissions for a Role\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.permission.viewRoles()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                result = self.permission.viewPermissions()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "3":
                self.accessibility("Role ID: ")
                role_id = self.get_accessible_input()
                result = self.permission.viewRolePermissions(role_id)
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
