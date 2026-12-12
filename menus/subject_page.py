from menus.accessibility_page import accessibility_page
from modules.subject import Subject


class subject_page(accessibility_page):
    def __init__(self, session):
        self.subject = Subject(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== SUBJECTS ==========\n1. View Subjects\n2. Add Subject\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.subject.viewSubjects()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Subject name: ")
                name = self.get_accessible_input()
                self.accessibility("Subject code: ")
                code = self.get_accessible_input()
                self.accessibility("Description (optional): ")
                description = self.get_accessible_input()
                result = self.subject.addSubject(name, code, description or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
