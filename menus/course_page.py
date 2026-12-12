from menus.accessibility_page import accessibility_page
from modules.course import Course


class course_page(accessibility_page):
    def __init__(self, session):
        self.course = Course(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== COURSES ==========\n1. View Courses\n2. Create Course\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.course.viewCourses()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Course title: ")
                title = self.get_accessible_input()
                self.accessibility("Description: ")
                description = self.get_accessible_input()
                self.accessibility("Class ID (optional): ")
                class_id = self.get_accessible_input()
                self.accessibility("Subject ID (optional): ")
                subject_id = self.get_accessible_input()
                result = self.course.addCourse(title, description or None, class_id or None, subject_id or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
