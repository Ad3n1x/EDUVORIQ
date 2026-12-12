from menus.accessibility_page import accessibility_page


class admin_page(accessibility_page):
    def admin_menu(self, session):
        self.accessibility("\n========== EDUVORIQ ADMINISTRATION ==========")
        self.accessibility("1. Open School Workspace")
        self.accessibility("0. Back")

        option = self.get_menu_option()

        if option == "1":
            from menus.school_dashboard_page import school_dashboard_page
            dashboard = self.share_accessibility(school_dashboard_page())
            dashboard.school_dashboard(session)
        elif option == "0":
            return
        else:
            self.accessibility("Invalid option.")
            self.admin_menu(session)
