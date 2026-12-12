from menus.accessibility_page import accessibility_page
from modules.permission import Permission


class school_dashboard_page(accessibility_page):
    def school_dashboard(self, session):
        school = session["school"]
        role = session["active_role"]
        permission = Permission(session)

        self.accessibility("\n========== EDUVORIQ SCHOOL WORKSPACE ==========")
        self.accessibility(f"School: {school['school_name']}")
        self.accessibility(f"Role: {role['role_name']}")

        if permission.hasAnyPermission(["classes.view", "subjects.view", "sessions.view", "enrollments.view"]):
            self.accessibility("1. Academics")
        if permission.hasAnyPermission(["assignments.view", "assignments.manage", "assignments.submit"]):
            self.accessibility("2. Assignments")
        if permission.hasAnyPermission(["attendance.view", "attendance.manage"]):
            self.accessibility("3. Attendance")
        if permission.hasAnyPermission(["classes.view", "classes.manage"]):
            self.accessibility("4. Class Management")
        if permission.hasAnyPermission(["announcements.view", "announcements.manage", "notifications.view"]):
            self.accessibility("5. Communication")
        if permission.hasAnyPermission(["courses.view", "courses.manage"]):
            self.accessibility("6. Courses")
        if permission.hasAnyPermission(["fees.view", "fees.manage", "invoices.view", "invoices.manage", "payments.view", "payments.manage"]):
            self.accessibility("7. Finance")
        if permission.hasAnyPermission(["lessons.view", "lessons.manage"]):
            self.accessibility("8. Lessons")
        if permission.hasAnyPermission(["course_enrollments.view", "course_enrollments.manage"]):
            self.accessibility("9. Learning Management")
        if permission.hasAnyPermission(["parents.view", "parents.manage"]):
            self.accessibility("10. Parents")
        if permission.isSchoolAdmin():
            self.accessibility("11. Permissions")
        if permission.hasAnyPermission(["quizzes.view", "quizzes.manage", "quizzes.attempt"]):
            self.accessibility("12. Quizzes")
        if permission.hasAnyPermission(["results.view", "invoices.view", "payments.view"]):
            self.accessibility("13. Reports")
        if permission.hasAnyPermission(["courses.view", "lessons.view"]):
            self.accessibility("14. Learning Resources")
        if permission.hasAnyPermission(["results.view", "results.manage"]):
            self.accessibility("15. Results")
        if permission.isSchoolAdmin():
            self.accessibility("16. Roles")
        if permission.hasAnyPermission(["staff.view", "staff.manage"]):
            self.accessibility("17. Staff")
        if permission.hasAnyPermission(["students.view", "students.manage"]):
            self.accessibility("18. Students")
        if permission.hasAnyPermission(["subjects.view", "subjects.manage"]):
            self.accessibility("19. Subjects")
        if permission.hasAnyPermission(["staff.view", "classes.manage"]):
            self.accessibility("20. Teachers")
        if permission.hasAnyPermission(["classes.view", "sessions.view"]):
            self.accessibility("21. Timetable")

        self.accessibility("0. Back to account menu")
        self.accessibility("Choose a module: ")
        choice = self.get_menu_option()

        if choice == "1" and permission.hasAnyPermission(["classes.view", "subjects.view", "sessions.view", "enrollments.view"]):
            from menus.academics_page import academics_page
            page = self.share_accessibility(academics_page(session))
        elif choice == "2" and permission.hasAnyPermission(["assignments.view", "assignments.manage", "assignments.submit"]):
            from menus.assignment_page import assignment_page
            page = self.share_accessibility(assignment_page(session))
        elif choice == "3" and permission.hasAnyPermission(["attendance.view", "attendance.manage"]):
            from menus.attendance_page import attendance_page
            page = self.share_accessibility(attendance_page(session))
        elif choice == "4" and permission.hasAnyPermission(["classes.view", "classes.manage"]):
            from menus.class_management_page import class_management_page
            page = self.share_accessibility(class_management_page(session))
        elif choice == "5" and permission.hasAnyPermission(["announcements.view", "announcements.manage", "notifications.view"]):
            from menus.communication_page import communication_page
            page = self.share_accessibility(communication_page(session))
        elif choice == "6" and permission.hasAnyPermission(["courses.view", "courses.manage"]):
            from menus.course_page import course_page
            page = self.share_accessibility(course_page(session))
        elif choice == "7" and permission.hasAnyPermission(["fees.view", "fees.manage", "invoices.view", "invoices.manage", "payments.view", "payments.manage"]):
            from menus.finance_page import finance_page
            page = self.share_accessibility(finance_page(session))
        elif choice == "8" and permission.hasAnyPermission(["lessons.view", "lessons.manage"]):
            from menus.lesson_page import lesson_page
            page = self.share_accessibility(lesson_page(session))
        elif choice == "9" and permission.hasAnyPermission(["course_enrollments.view", "course_enrollments.manage"]):
            from menus.lms_page import lms_page
            page = self.share_accessibility(lms_page(session))
        elif choice == "10" and permission.hasAnyPermission(["parents.view", "parents.manage"]):
            from menus.parent_page import parent_page
            page = self.share_accessibility(parent_page(session))
        elif choice == "11" and permission.isSchoolAdmin():
            from menus.permission_page import permission_page
            page = self.share_accessibility(permission_page(session))
        elif choice == "12" and permission.hasAnyPermission(["quizzes.view", "quizzes.manage", "quizzes.attempt"]):
            from menus.quiz_page import quiz_page
            page = self.share_accessibility(quiz_page(session))
        elif choice == "13" and permission.hasAnyPermission(["results.view", "invoices.view", "payments.view"]):
            from menus.reports_page import reports_page
            page = self.share_accessibility(reports_page(session))
        elif choice == "14" and permission.hasAnyPermission(["courses.view", "lessons.view"]):
            from menus.resource_page import resource_page
            page = self.share_accessibility(resource_page(session))
        elif choice == "15" and permission.hasAnyPermission(["results.view", "results.manage"]):
            from menus.results_page import results_page
            page = self.share_accessibility(results_page(session))
        elif choice == "16" and permission.isSchoolAdmin():
            from menus.role_page import role_page
            page = self.share_accessibility(role_page(session))
        elif choice == "17" and permission.hasAnyPermission(["staff.view", "staff.manage"]):
            from menus.staff_page import staff_page
            page = self.share_accessibility(staff_page(session))
        elif choice == "18" and permission.hasAnyPermission(["students.view", "students.manage"]):
            from menus.student_page import student_page
            page = self.share_accessibility(student_page(session))
        elif choice == "19" and permission.hasAnyPermission(["subjects.view", "subjects.manage"]):
            from menus.subject_page import subject_page
            page = self.share_accessibility(subject_page(session))
        elif choice == "20" and permission.hasAnyPermission(["staff.view", "classes.manage"]):
            from menus.teacher_page import teacher_page
            page = self.share_accessibility(teacher_page(session))
        elif choice == "21" and permission.hasAnyPermission(["classes.view", "sessions.view"]):
            from menus.timetable_page import timetable_page
            page = self.share_accessibility(timetable_page(session))
        elif choice == "0":
            return
        else:
            self.accessibility("You do not have permission to access that module or the option is invalid.")
            return self.school_dashboard(session)

        page.module_page(session)
        return self.school_dashboard(session)
