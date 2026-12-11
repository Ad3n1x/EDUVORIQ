from menus.accessibility_page import accessibility_page


class admin_page(accessibility_page):
    """Administrative landing page for a school administrator."""

    def admin_menu(self, session):
        school = session.get("school", {})
        role = session.get("active_role", {})
        self.accessibility("\\n========== EDUVORIQ ADMINISTRATION ==========")
        self.accessibility(f"School: {school.get('school_name', 'Current school')}")
        self.accessibility(f"Signed in as: {role.get('role_name', 'Administrator')}")
        self.accessibility("1. Open school workspace")
        self.accessibility("0. Back to account menu")
        self.accessibility("Enter your option: ")
        option = self.get_menu_option()
        if option == "1":
            from menus.school_dashboard_page import school_dashboard_page
            dashboard = self.share_accessibility(school_dashboard_page())
            dashboard.school_dashboard(session)
        elif option == "0":
            return
        else:
            self.accessibility("Invalid option.")
            return self.admin_menu(session)
