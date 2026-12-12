from menus.accessibility_page import accessibility_page
from modules.staff import Staff


class staff_page(accessibility_page):
    def __init__(self, session):
        self.staff = Staff(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== STAFF ==========\n1. View Staff\n2. Add Staff Member\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.staff.viewStaff()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Staff number: ")
                number = self.get_accessible_input()
                self.accessibility("First name: ")
                first_name = self.get_accessible_input()
                self.accessibility("Last name: ")
                last_name = self.get_accessible_input()
                self.accessibility("Email (optional): ")
                email = self.get_accessible_input()
                self.accessibility("Phone (optional): ")
                phone = self.get_accessible_input()
                self.accessibility("Department (optional): ")
                department = self.get_accessible_input()
                self.accessibility("Designation (optional): ")
                designation = self.get_accessible_input()
                result = self.staff.addStaff(number, first_name, last_name, email or None, phone or None, department or None, designation or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
