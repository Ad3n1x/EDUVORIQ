from menus.accessibility_page import accessibility_page
from modules.reports import Reports


class reports_page(accessibility_page):
    def __init__(self, session):
        self.reports = Reports(session)

    def module_page(self, session=None):
        self.accessibility("\n========== SCHOOL REPORTS ==========")
        result = self.reports.schoolSummary()
        self.accessibility(result["message"])
        for label, total in result["data"]:
            self.accessibility(f"{label}: {total}")
        self.accessibility("Press Enter to return.")
        input()
