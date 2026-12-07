from modules.user import User

class main_menu(User):
    def createUser(self):
        username = input("Enter username: ")
        email = input("Enter email: ")
        password = input("Enter password: ")
        first_name = input("Enter First Name: ")
        last_name = input("Enter last name: ")
        middle_name = input("Enter middle name: ")
        phone = input("Enter phone: ")
        create = self.registerUser(username,first_name,last_name,middle_name,email,phone,password)
        if create["status"]:
            print(create["message"])
            self.main_menu()
        else:
            print(create["message"])
        
    def LoginUser(self):
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        login = self.Login_account(email,password)
        if login["status"]:
            print(login["message"])
            account = login["user"]
            from menus.user_page import user_page
            page = user_page()
            page.user_page(account)
        else:
            print(login["message"])
            self.LoginUser()
        
    def main_menu(self):
        print("""
            ========================================
                HYBRID SMS + LMS
            ========================================
            1. Create User Account
            2. Login
            3. About System
            4. Help
            0. Exit
            ========================================
          """)
        option = input("Enter your option: ")
        if option == "1":
            self.createUser()
        elif option == "2":
            self.LoginUser()
        elif option == "3":
            print("About System")
        elif option == "0":
            print("Exiting...")
            exit()