from menus.accessibility_page import accessibility_page


class school_dashboard_page(accessibility_page):
    MODULES = (
        ("1", "Academics", "academics_page", "AcademicsPage"),
        ("2", "Assignments", "assignment_page", "AssignmentPage"),
        ("3", "Attendance", "attendance_page", "AttendancePage"),
        ("4", "Class Management", "class_management_page", "ClassManagementPage"),
        ("5", "Communication", "communication_page", "CommunicationPage"),
        ("6", "Courses", "course_page", "CoursePage"),
        ("7", "Finance", "finance_page", "FinancePage"),
        ("8", "Lessons", "lesson_page", "LessonPage"),
        ("9", "Learning Management", "lms_page", "LmsPage"),
        ("10", "Parents", "parent_page", "ParentPage"),
        ("11", "Permissions", "permission_page", "PermissionPage"),
        ("12", "Quizzes", "quiz_page", "QuizPage"),
        ("13", "Reports", "reports_page", "ReportsPage"),
        ("14", "Learning Resources", "resource_page", "ResourcePage"),
        ("15", "Results", "results_page", "ResultsPage"),
        ("16", "Roles", "role_page", "RolePage"),
        ("17", "Staff", "staff_page", "StaffPage"),
        ("18", "Students", "student_page", "StudentPage"),
        ("19", "Subjects", "subject_page", "SubjectPage"),
        ("20", "Teachers", "teacher_page", "TeacherPage"),
        ("21", "Timetable", "timetable_page", "TimetablePage"),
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
