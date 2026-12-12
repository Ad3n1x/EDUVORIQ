from menus.accessibility_page import accessibility_page
from modules.role import Role


class role_page(accessibility_page):
    def __init__(self, session):
        self.role = Role(session)

    def module_page(self, session=None):
        if not self.role.permission.isSchoolAdmin():
            self.accessibility("Only an Administrator or Principal can manage roles")
            return

        while True:
            self.accessibility("\n========== ROLE MANAGEMENT ==========\n1. View Roles\n2. Assign Role to School User\n3. Remove Role from School User\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.role.viewRoles()
                self.accessibility(result["message"])
                if result["status"]:
                    for row in result["data"]:
                        self.accessibility(str(row))
            elif option in ("2", "3"):
                self.accessibility("School User ID: ")
                school_user_id = self.get_accessible_input()
                self.accessibility("Role ID: ")
                role_id = self.get_accessible_input()
                if option == "2":
                    result = self.role.assignRole(school_user_id, role_id)
                else:
                    result = self.role.removeRole(school_user_id, role_id)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
