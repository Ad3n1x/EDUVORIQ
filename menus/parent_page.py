from menus.accessibility_page import accessibility_page
from modules.parent import Parent


class parent_page(accessibility_page):
    def __init__(self, session):
        self.parent = Parent(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== PARENTS / GUARDIANS ==========\n1. View Parents\n2. Add Parent Record\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.parent.viewParents()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("First name: ")
                first_name = self.get_accessible_input()
                self.accessibility("Last name: ")
                last_name = self.get_accessible_input()
                self.accessibility("Phone: ")
                phone = self.get_accessible_input()
                self.accessibility("Email (optional): ")
                email = self.get_accessible_input()
                self.accessibility("Address (optional): ")
                address = self.get_accessible_input()
                self.accessibility("Occupation (optional): ")
                occupation = self.get_accessible_input()
                result = self.parent.addParent(first_name, last_name, phone, email or None, address or None, occupation or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
