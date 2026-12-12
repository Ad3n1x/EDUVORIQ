from menus.accessibility_page import accessibility_page
from modules.attendance import Attendance


class attendance_page(accessibility_page):
    def __init__(self, session):
        self.attendance = Attendance(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== ATTENDANCE ==========\n1. View Attendance\n2. Record Attendance\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                self.accessibility("Date (YYYY-MM-DD) or press Enter for all: ")
                date = self.get_accessible_input()
                result = self.attendance.viewAttendance(date or None)
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Enrollment ID: ")
                enrollment_id = self.get_accessible_input()
                self.accessibility("Attendance date (YYYY-MM-DD): ")
                date = self.get_accessible_input()
                self.accessibility("Status (present/absent/late/excused): ")
                status = self.get_accessible_input().lower()
                self.accessibility("Remarks (optional): ")
                remarks = self.get_accessible_input()
                result = self.attendance.recordAttendance(enrollment_id, date, status, remarks or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
