from menus.accessibility_page import accessibility_page
from modules.class_management import ClassManagement


class class_management_page(accessibility_page):
    def __init__(self, session):
        self.classes = ClassManagement(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== CLASS MANAGEMENT ==========\n1. View Classes\n2. Add Class\n3. Change Class Status\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.classes.viewClasses()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Class name: ")
                name = self.get_accessible_input()
                self.accessibility("Class code: ")
                code = self.get_accessible_input()
                self.accessibility("Description: ")
                description = self.get_accessible_input()
                self.accessibility("Capacity: ")
                capacity = self.get_accessible_input()
                result = self.classes.addClass(name, code, description or None, capacity or None)
                self.accessibility(result["message"])
            elif option == "3":
                self.accessibility("Class ID: ")
                class_id = self.get_accessible_input()
                self.accessibility("Status (active/inactive): ")
                status = self.get_accessible_input().lower()
                result = self.classes.updateClassStatus(class_id, status)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
