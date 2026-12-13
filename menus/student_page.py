from menus.accessibility_page import accessibility_page
from modules.student import Student
from modules.permission import Permission


class student_page(accessibility_page):
    def __init__(self, session):
        self.student = Student(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== STUDENTS ==========\n1. View Students\n2. Add Student Record\n3. Update Student Status\n4. Student Academic Progression\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.student.viewStudents()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Admission number: ")
                admission = self.get_accessible_input()
                self.accessibility("First name: ")
                first_name = self.get_accessible_input()
                self.accessibility("Last name: ")
                last_name = self.get_accessible_input()
                self.accessibility("Gender (male/female/other): ")
                gender = self.get_accessible_input().lower()
                self.accessibility("Date of birth (YYYY-MM-DD, optional): ")
                dob = self.get_accessible_input()
                self.accessibility("Email (optional): ")
                email = self.get_accessible_input()
                self.accessibility("Phone (optional): ")
                phone = self.get_accessible_input()
                self.accessibility("Address (optional): ")
                address = self.get_accessible_input()
                result = self.student.addStudent(admission, first_name, last_name, gender or None, dob or None, email or None, phone or None, address or None)
                self.accessibility(result["message"])
            elif option == "3":
                self.accessibility("Student ID: ")
                student_id = self.get_accessible_input()
                self.accessibility("Status (active/inactive/graduated/transferred/suspended): ")
                status = self.get_accessible_input().lower()
                result = self.student.updateStudentStatus(student_id, status)
                self.accessibility(result["message"])
            elif option == "4":
                permission = Permission(session)
                if permission.isSchoolAdmin() or permission.hasAnyPermission(["students.manage", "enrollments.manage"]):
                    from menus.progression_page import progression_page
                    page = self.share_accessibility(progression_page(session))
                    page.module_page(session)
                else:
                    self.accessibility("You do not have permission to manage student academic progression.")\n            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
