from menus.accessibility_page import accessibility_page
from modules.communication import Communication


class communication_page(accessibility_page):
    def __init__(self, session):
        self.communication = Communication(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== COMMUNICATION ==========\n1. View Announcements\n2. Create Announcement\n3. View My Notifications\n4. Mark Notification as Read\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.communication.viewAnnouncements()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Announcement title: ")
                title = self.get_accessible_input()
                self.accessibility("Announcement content: ")
                content = self.get_accessible_input()
                self.accessibility("Target role ID (optional, blank for everyone): ")
                role_id = self.get_accessible_input()
                result = self.communication.createAnnouncement(title, content, role_id or None)
                self.accessibility(result["message"])
            elif option == "3":
                result = self.communication.viewNotifications()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "4":
                self.accessibility("Notification ID: ")
                notification_id = self.get_accessible_input()
                result = self.communication.markNotificationRead(notification_id)
                self.accessibility(result["message"])
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
