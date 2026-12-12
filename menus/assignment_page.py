from menus.accessibility_page import accessibility_page
from modules.assignment import Assignment


class assignment_page(accessibility_page):
    def __init__(self, session):
        self.assignment = Assignment(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== ASSIGNMENTS ==========\n1. View Assignments\n2. Create Assignment\n3. View Submissions\n4. Grade Submission\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.assignment.viewAssignments()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Course ID: ")
                course_id = self.get_accessible_input()
                self.accessibility("Assignment title: ")
                title = self.get_accessible_input()
                self.accessibility("Description: ")
                description = self.get_accessible_input()
                self.accessibility("Total marks: ")
                marks = self.get_accessible_input()
                self.accessibility("Due date (YYYY-MM-DD HH:MM:SS): ")
                due = self.get_accessible_input()
                result = self.assignment.addAssignment(course_id, title, description, marks, due or None)
                self.accessibility(result["message"])
            elif option == "3":
                self.accessibility("Assignment ID: ")
                assignment_id = self.get_accessible_input()
                result = self.assignment.viewSubmissions(assignment_id)
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "4":
                self.accessibility("Submission ID: ")
                submission_id = self.get_accessible_input()
                self.accessibility("Marks awarded: ")
                marks = self.get_accessible_input()
                self.accessibility("Feedback: ")
                feedback = self.get_accessible_input()
                result = self.assignment.gradeSubmission(submission_id, marks, feedback)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
