from menus.accessibility_page import accessibility_page
from modules.academics import Academics


class academics_page(accessibility_page):
    def __init__(self, session):
        self.academics = Academics(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== ACADEMICS ==========\n1. View Academic Sessions\n2. Add Academic Session\n3. View Terms\n4. Add Term\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.academics.viewSessions()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Session name: ")
                name = self.get_accessible_input()
                self.accessibility("Start date (YYYY-MM-DD): ")
                start = self.get_accessible_input()
                self.accessibility("End date (YYYY-MM-DD): ")
                end = self.get_accessible_input()
                result = self.academics.addSession(name, start, end)
                self.accessibility(result["message"])
            elif option == "3":
                result = self.academics.viewTerms()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "4":
                self.accessibility("Academic session ID: ")
                session_id = self.get_accessible_input()
                self.accessibility("Term name: ")
                name = self.get_accessible_input()
                self.accessibility("Term number: ")
                number = self.get_accessible_input()
                self.accessibility("Start date (YYYY-MM-DD): ")
                start = self.get_accessible_input()
                self.accessibility("End date (YYYY-MM-DD): ")
                end = self.get_accessible_input()
                result = self.academics.addTerm(session_id, name, number, start, end)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
