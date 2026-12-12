from menus.accessibility_page import accessibility_page


class school_dashboard_page(accessibility_page):
    MODULES = (
        ("1", "Academics", "academics_page", "academics_page"),
        ("2", "Assignments", "assignment_page", "assignment_page"),
        ("3", "Attendance", "attendance_page", "attendance_page"),
        ("4", "Class Management", "class_management_page", "class_management_page"),
        ("5", "Communication", "communication_page", "communication_page"),
        ("6", "Courses", "course_page", "course_page"),
        ("7", "Finance", "finance_page", "finance_page"),
        ("8", "Lessons", "lesson_page", "lesson_page"),
        ("9", "Learning Management", "lms_page", "lms_page"),
        ("10", "Parents", "parent_page", "parent_page"),
        ("11", "Permissions", "permission_page", "permission_page"),
        ("12", "Quizzes", "quiz_page", "quiz_page"),
        ("13", "Reports", "reports_page", "reports_page"),
        ("14", "Learning Resources", "resource_page", "resource_page"),
        ("15", "Results", "results_page", "results_page"),
        ("16", "Roles", "role_page", "role_page"),
        ("17", "Staff", "staff_page", "staff_page"),
        ("18", "Students", "student_page", "student_page"),
        ("19", "Subjects", "subject_page", "subject_page"),
        ("20", "Teachers", "teacher_page", "teacher_page"),
        ("21", "Timetable", "timetable_page", "timetable_page"),
    )

    def school_dashboard(self, session):
        school = session.get("school", {})
        role = session.get("active_role", {})
        self.accessibility("\n========== EDUVORIQ SCHOOL WORKSPACE ==========")
        self.accessibility(f"School: {school.get('school_name', 'Current school')}")
        self.accessibility(f"Role: {role.get('role_name', 'School user')}")
        for number, label, _, _ in self.MODULES:
            self.accessibility(f"{number}. {label}")
        self.accessibility("0. Back to account menu")
        self.accessibility("Choose a module: ")
        choice = self.get_menu_option()
        if choice == "0":
            return
        selected = next((item for item in self.MODULES if item[0] == choice), None)
        if selected is None:
            self.accessibility("Invalid option.")
            return self.school_dashboard(session)
        _, _, module_name, class_name = selected
        module = __import__(f"menus.{module_name}", fromlist=[class_name])
        page_class = getattr(module, class_name)
        page = self.share_accessibility(page_class(session))
        page.module_page(session)
        return self.school_dashboard(session)
