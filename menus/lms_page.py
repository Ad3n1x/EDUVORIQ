from menus.accessibility_page import accessibility_page
from modules.lms import Lms


class lms_page(accessibility_page):
    def __init__(self, session):
        self.lms = Lms(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== LEARNING MANAGEMENT ==========\n1. View Published Learning Content\n2. View Published Assignments\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.lms.viewLearningContent()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                result = self.lms.viewPublishedAssignments()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
