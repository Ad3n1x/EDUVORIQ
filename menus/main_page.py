from modules.user import User
from menus.accessibility_page import accessibility_page


class main_menu(User, accessibility_page):
    def createUser(self):
        self.accessibility("Enter username: ")
        username = self.get_accessible_input()

        self.accessibility("Enter email: ")
        email = self.get_accessible_input()

        self.accessibility("Enter password: ")
        password = input()

        self.accessibility("Enter First Name: ")
        first_name = self.get_accessible_input()

        self.accessibility("Enter last name: ")
        last_name = self.get_accessible_input()

        self.accessibility("Enter middle name: ")
        middle_name = self.get_accessible_input()

        self.accessibility("Enter phone: ")
        phone = self.get_accessible_input()

        create = self.registerUser(
            username, first_name, last_name,
            middle_name, email, phone, password
        )

        self.accessibility(create["message"])

        if create["status"]:
            self.main_menu()

    def LoginUser(self):
        self.accessibility("Enter your email: ")
        email = self.get_accessible_input()

        self.accessibility("Enter your password: ")
        password = input()

        login = self.Login_account(email, password)

        self.accessibility(login["message"])

        if login["status"]:
            user = login["user"]
            from menus.user_page import user_page
            page = self.share_accessibility(user_page())
            page.user_page(user)
        else:
            self.LoginUser()

    def main_menu(self):
        text = """
        WELCOME TO EDUVORIQ

        1. Create User Account

        2. Login

        3. About System

        4. Help

        0. Exit

        """
        self.accessibility(text)
        self.accessibility("Enter your option: ")
        option = self.get_menu_option()

        if option == "1":
            self.createUser()
        elif option == "2":
            self.LoginUser()
        elif option == "3":
            self.accessibility("About System")
        elif option == "4":
            self.accessibility("Help")
        elif option == "0":
            self.accessibility("Exiting...")
            exit()
        else:
            self.accessibility("Invalid option. Please try again.")
            self.main_menu()
