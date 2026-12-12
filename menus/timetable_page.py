from menus.accessibility_page import accessibility_page
from modules.timetable import Timetable


class timetable_page(accessibility_page):
    def __init__(self, session):
        self.timetable = Timetable(session)

    def module_page(self, session=None):
        result = self.timetable.viewTimetableSetup()
        self.accessibility(result["message"])
        self.accessibility("Press Enter to return.")
        input()
