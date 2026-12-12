from menus.accessibility_page import accessibility_page
from modules.teacher import Teacher


class teacher_page(accessibility_page):
    def __init__(self, session):
        self.teacher = Teacher(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== TEACHERS ==========")
            if self.teacher.permission.hasPermission("staff.view"):
                self.accessibility("1. View Teachers")
            if self.teacher.permission.hasPermission("classes.manage"):
                self.accessibility("2. Assign Teacher to Class Subject")
            self.accessibility("0. Back")
            option = self.get_menu_option()

            if option == "1":
                result = self.teacher.viewTeachers()
                self.accessibility(result["message"])
                if result["status"]:
                    for row in result["data"]:
                        self.accessibility(str(row))
            elif option == "2":
                if not self.teacher.permission.hasPermission("classes.manage"):
                    self.accessibility("You do not have permission to assign teachers")
                    continue
                self.accessibility("Class ID: ")
                class_id = self.get_accessible_input()
                self.accessibility("Subject ID: ")
                subject_id = self.get_accessible_input()
                self.accessibility("Staff ID: ")
                staff_id = self.get_accessible_input()
                result = self.teacher.assignTeacherToSubject(class_id, subject_id, staff_id)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
