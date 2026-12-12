from menus.accessibility_page import accessibility_page
from modules.staff import Staff


class staff_page(accessibility_page):
    def __init__(self, session):
        self.staff = Staff(session)

    def module_page(self, session=None):
        while True:
            if self.staff.permission.hasPermission("staff.view"):
                self.accessibility("\n========== STAFF ==========\n1. View Staff")
            else:
                self.accessibility("\n========== STAFF ==========")

            if self.staff.permission.isSchoolAdmin():
                self.accessibility("2. Create Staff Account")
            self.accessibility("0. Back")
            option = self.get_menu_option()

            if option == "1":
                result = self.staff.viewStaff()
                self.accessibility(result["message"])
                if result["status"]:
                    for row in result["data"]:
                        self.accessibility(str(row))
            elif option == "2":
                if not self.staff.permission.isSchoolAdmin():
                    self.accessibility("Only an Administrator or Principal can create staff accounts")
                    continue

                roles = self.staff.viewStaffRoles()
                if not roles["status"]:
                    self.accessibility(roles["message"])
                    continue

                self.accessibility("\nAvailable staff roles:")
                for role in roles["data"]:
                    self.accessibility(str(role["role_id"]) + ". " + role["role_name"])

                self.accessibility("Role ID: ")
                role_id = self.get_accessible_input()
                self.accessibility("Username: ")
                username = self.get_accessible_input()
                self.accessibility("First name: ")
                first_name = self.get_accessible_input()
                self.accessibility("Last name: ")
                last_name = self.get_accessible_input()
                self.accessibility("Middle name (optional): ")
                middle_name = self.get_accessible_input()
                self.accessibility("Email: ")
                email = self.get_accessible_input()
                self.accessibility("Phone (optional): ")
                phone = self.get_accessible_input()
                self.accessibility("Password: ")
                password = input()
                self.accessibility("Staff number: ")
                staff_number = self.get_accessible_input()
                self.accessibility("Department (optional): ")
                department = self.get_accessible_input()
                self.accessibility("Designation (optional): ")
                designation = self.get_accessible_input()

                result = self.staff.addStaffAccount(
                    username, first_name, last_name, middle_name or None,
                    email, phone or None, password, staff_number,
                    department or None, designation or None, role_id
                )
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
