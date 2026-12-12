from menus.accessibility_page import accessibility_page
from modules.quiz import Quiz


class quiz_page(accessibility_page):
    def __init__(self, session):
        self.quiz = Quiz(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== QUIZZES ==========\n1. View Quizzes\n2. Create Quiz\n3. View Quiz Questions\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.quiz.viewQuizzes()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Course ID: ")
                course_id = self.get_accessible_input()
                self.accessibility("Quiz title: ")
                title = self.get_accessible_input()
                self.accessibility("Description: ")
                description = self.get_accessible_input()
                self.accessibility("Instructions: ")
                instructions = self.get_accessible_input()
                self.accessibility("Duration in minutes (optional): ")
                duration = self.get_accessible_input()
                self.accessibility("Total marks: ")
                total = self.get_accessible_input() or "0"
                self.accessibility("Pass marks: ")
                passed = self.get_accessible_input() or "0"
                result = self.quiz.addQuiz(course_id, title, description or None, instructions or None, duration or None, total, passed)
                self.accessibility(result["message"])
            elif option == "3":
                self.accessibility("Quiz ID: ")
                quiz_id = self.get_accessible_input()
                result = self.quiz.viewQuestions(quiz_id)
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
