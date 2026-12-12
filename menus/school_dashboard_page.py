from menus.accessibility_page import accessibility_page


class school_dashboard_page(accessibility_page):
    def school_dashboard(self, session):
        school = session["school"]
        role = session["active_role"]

        self.accessibility("\n========== EDUVORIQ SCHOOL WORKSPACE ==========")
        self.accessibility(f"School: {school['school_name']}")
        self.accessibility(f"Role: {role['role_name']}")
        self.accessibility("1. Academics")
        self.accessibility("2. Assignments")
        self.accessibility("3. Attendance")
        self.accessibility("4. Class Management")
        self.accessibility("5. Communication")
        self.accessibility("6. Courses")
        self.accessibility("7. Finance")
        self.accessibility("8. Lessons")
        self.accessibility("9. Learning Management")
        self.accessibility("10. Parents")
        self.accessibility("11. Permissions")
        self.accessibility("12. Quizzes")
        self.accessibility("13. Reports")
        self.accessibility("14. Learning Resources")
        self.accessibility("15. Results")
        self.accessibility("16. Roles")
        self.accessibility("17. Staff")
        self.accessibility("18. Students")
        self.accessibility("19. Subjects")
        self.accessibility("20. Teachers")
        self.accessibility("21. Timetable")
        self.accessibility("0. Back to account menu")

        self.accessibility("Choose a module: ")
        choice = self.get_menu_option()

        if choice == "1":
            from menus.academics_page import academics_page
            page = self.share_accessibility(academics_page(session))
        elif choice == "2":
            from menus.assignment_page import assignment_page
            page = self.share_accessibility(assignment_page(session))
        elif choice == "3":
            from menus.attendance_page import attendance_page
            page = self.share_accessibility(attendance_page(session))
        elif choice == "4":
            from menus.class_management_page import class_management_page
            page = self.share_accessibility(class_management_page(session))
        elif choice == "5":
            from menus.communication_page import communication_page
            page = self.share_accessibility(communication_page(session))
        elif choice == "6":
            from menus.course_page import course_page
            page = self.share_accessibility(course_page(session))
        elif choice == "7":
            from menus.finance_page import finance_page
            page = self.share_accessibility(finance_page(session))
        elif choice == "8":
            from menus.lesson_page import lesson_page
            page = self.share_accessibility(lesson_page(session))
        elif choice == "9":
            from menus.lms_page import lms_page
            page = self.share_accessibility(lms_page(session))
        elif choice == "10":
            from menus.parent_page import parent_page
            page = self.share_accessibility(parent_page(session))
        elif choice == "11":
            from menus.permission_page import permission_page
            page = self.share_accessibility(permission_page(session))
        elif choice == "12":
            from menus.quiz_page import quiz_page
            page = self.share_accessibility(quiz_page(session))
        elif choice == "13":
            from menus.reports_page import reports_page
            page = self.share_accessibility(reports_page(session))
        elif choice == "14":
            from menus.resource_page import resource_page
            page = self.share_accessibility(resource_page(session))
        elif choice == "15":
            from menus.results_page import results_page
            page = self.share_accessibility(results_page(session))
        elif choice == "16":
            from menus.role_page import role_page
            page = self.share_accessibility(role_page(session))
        elif choice == "17":
            from menus.staff_page import staff_page
            page = self.share_accessibility(staff_page(session))
        elif choice == "18":
            from menus.student_page import student_page
            page = self.share_accessibility(student_page(session))
        elif choice == "19":
            from menus.subject_page import subject_page
            page = self.share_accessibility(subject_page(session))
        elif choice == "20":
            from menus.teacher_page import teacher_page
            page = self.share_accessibility(teacher_page(session))
        elif choice == "21":
            from menus.timetable_page import timetable_page
            page = self.share_accessibility(timetable_page(session))
        elif choice == "0":
            return
        else:
            self.accessibility("Invalid option.")
            return self.school_dashboard(session)

        page.module_page(session)
        return self.school_dashboard(session)
