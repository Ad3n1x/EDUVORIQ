from menus.accessibility_page import accessibility_page
from modules.progression import Progression


class progression_page(accessibility_page):
    def __init__(self, session):
        self.progression = Progression(session)

    def _showRows(self, result):
        self.accessibility(result["message"])
        for row in result.get("data", []):
            self.accessibility(str(row))

    def _selectClassAndSession(self):
        classes = self.progression.viewClasses()
        sessions = self.progression.viewSessions()
        if not classes["status"] or not sessions["status"]:
            self.accessibility(classes["message"] if not classes["status"] else sessions["message"])
            return None, None

        self.accessibility("\nAvailable classes:")
        for row in classes["data"]:
            self.accessibility(str(row))
        self.accessibility("Target class ID: ")
        class_id = self.get_accessible_input()
        if not any(str(row["class_id"]) == class_id for row in classes["data"]):
            self.accessibility("Invalid class ID.")
            return None, None

        self.accessibility("\nAvailable academic sessions:")
        for row in sessions["data"]:
            self.accessibility(str(row))
        self.accessibility("Target session ID: ")
        session_id = self.get_accessible_input()
        if not any(str(row["session_id"]) == session_id for row in sessions["data"]):
            self.accessibility("Invalid academic session ID.")
            return None, None
        return class_id, session_id

    def module_page(self, session=None):
        while True:
            self.accessibility(
                "\n========== STUDENT ACADEMIC PROGRESSION ==========\n"
                "1. View Current Enrollments\n"
                "2. Enroll Student\n"
                "3. Promote or Repeat One Student\n"
                "4. Bulk Promote a Class\n"
                "5. View Student Academic History\n"
                "6. View Student Transcript\n"
                "0. Back"
            )
            option = self.get_menu_option()

            if option == "1":
                self._showRows(self.progression.viewCurrentEnrollments())

            elif option == "2":
                students = self.progression.viewStudentsWithoutEnrollment()
                self._showRows(students)
                if not students["data"]:
                    continue
                self.accessibility("Student ID to enroll: ")
                student_id = self.get_accessible_input()
                if not any(str(row["student_id"]) == student_id for row in students["data"]):
                    self.accessibility("Invalid student ID.")
                    continue
                class_id, session_id = self._selectClassAndSession()
                if class_id and session_id:
                    result = self.progression.enrollStudent(student_id, class_id, session_id)
                    self.accessibility(result["message"])

            elif option == "3":
                current = self.progression.viewCurrentEnrollments()
                self._showRows(current)
                if not current["data"]:
                    continue
                self.accessibility("Source enrollment ID: ")
                enrollment_id = self.get_accessible_input()
                selected = next((row for row in current["data"] if str(row["enrollment_id"]) == enrollment_id), None)
                if not selected:
                    self.accessibility("Invalid active enrollment ID.")
                    continue
                self.accessibility("1. Promote to another class\n2. Repeat the same class")
                action = self.get_menu_option()
                class_id, session_id = self._selectClassAndSession()
                if class_id and session_id and action in ("1", "2"):
                    result = self.progression.progressStudent(
                        enrollment_id, class_id, session_id, action == "2"
                    )
                    self.accessibility(result["message"])
                elif action not in ("1", "2"):
                    self.accessibility("Invalid option.")

            elif option == "4":
                self._showRows(self.progression.viewCurrentEnrollments())
                self.accessibility("Source class ID: ")
                source_class = self.get_accessible_input()
                self.accessibility("Source session ID: ")
                source_session = self.get_accessible_input()
                self.accessibility("Choose the destination class and session.")
                target_class, target_session = self._selectClassAndSession()
                if target_class and target_session:
                    self.accessibility(
                        "This will promote every active student in the selected source class and session. Continue? (yes/no): "
                    )
                    confirm = self.get_accessible_input().strip().lower()
                    if confirm == "yes":
                        result = self.progression.promoteClass(
                            source_class, source_session, target_class, target_session
                        )
                        self.accessibility(result["message"])
                    else:
                        self.accessibility("Bulk promotion cancelled.")

            elif option in ("5", "6"):
                self.accessibility("Student ID: ")
                student_id = self.get_accessible_input()
                result = (
                    self.progression.viewStudentHistory(student_id)
                    if option == "5"
                    else self.progression.viewStudentTranscript(student_id)
                )
                self._showRows(result)

            elif option == "0":
                return

            else:
                self.accessibility("Invalid option.")
