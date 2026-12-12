from menus.accessibility_page import accessibility_page
from modules.results import Results


class results_page(accessibility_page):
    def __init__(self, session):
        self.results = Results(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== RESULTS ==========\n1. View Assessments\n2. Create Assessment\n3. View Results\n4. Enter Result\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.results.viewAssessments()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Class ID: ")
                class_id = self.get_accessible_input()
                self.accessibility("Subject ID: ")
                subject_id = self.get_accessible_input()
                self.accessibility("Academic session ID: ")
                session_id = self.get_accessible_input()
                self.accessibility("Term ID: ")
                term_id = self.get_accessible_input()
                self.accessibility("Assessment title: ")
                title = self.get_accessible_input()
                self.accessibility("Assessment type (test/assignment/examination/project/practical): ")
                kind = self.get_accessible_input().lower()
                self.accessibility("Total marks: ")
                marks = self.get_accessible_input()
                self.accessibility("Assessment date (YYYY-MM-DD, optional): ")
                date = self.get_accessible_input()
                result = self.results.addAssessment(class_id, subject_id, session_id, term_id, title, kind, marks, date or None)
                self.accessibility(result["message"])
            elif option == "3":
                result = self.results.viewResults()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "4":
                self.accessibility("Class ID: ")
                class_id = self.get_accessible_input()
                self.accessibility("Assessment ID: ")
                assessment_id = self.get_accessible_input()
                self.accessibility("Enrollment ID: ")
                enrollment_id = self.get_accessible_input()
                self.accessibility("Marks obtained: ")
                marks = self.get_accessible_input()
                self.accessibility("Grade (optional): ")
                grade = self.get_accessible_input()
                self.accessibility("Remarks (optional): ")
                remarks = self.get_accessible_input()
                result = self.results.enterResult(class_id, assessment_id, enrollment_id, marks, grade or None, remarks or None)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
