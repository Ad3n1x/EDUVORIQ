from menus.accessibility_page import accessibility_page
from modules.lesson import Lesson


class lesson_page(accessibility_page):
    def __init__(self, session):
        self.lesson = Lesson(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== LESSONS ==========\n1. View Lessons\n2. Add Lesson\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                self.accessibility("Course ID (optional): ")
                course_id = self.get_accessible_input()
                result = self.lesson.viewLessons(course_id or None)
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Course ID: ")
                course_id = self.get_accessible_input()
                self.accessibility("Lesson title: ")
                title = self.get_accessible_input()
                self.accessibility("Lesson content: ")
                content = self.get_accessible_input()
                self.accessibility("Lesson type (text/video/document/link/mixed): ")
                lesson_type = self.get_accessible_input().lower() or "text"
                self.accessibility("Resource URL (optional): ")
                url = self.get_accessible_input()
                self.accessibility("Position: ")
                position = self.get_accessible_input() or "1"
                result = self.lesson.addLesson(course_id, title, content or None, lesson_type, url or None, position)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
