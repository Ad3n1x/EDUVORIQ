from database import connect
from modules import User
from menus.accessibility_page import accessibility_page

conn = connect()

class user_page(User, accessibility_page):
    def userUpdate(self,user):

        self.accessibility("""
        1. Username
        2. Firstname
        3. Lastname
        4. Middlename
        5. Email
        6. Phone
        7. Password
        8. All Information
        0. Back

        """)

        self.accessibility("Enter your option: ")
        option = self.get_menu_option()

        if option == "1":
            self.accessibility("Enter the new username: ")
            value = self.get_accessible_input()
            response = super().updateUser(
                user,
                username=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "2":
            self.accessibility("Enter new first name: ")
            value = self.get_accessible_input()
            response = super().updateUser(
                user,
                first_name=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "3":
            self.accessibility("Enter new last name: ")
            value = self.get_accessible_input()

            response = super().updateUser(
                user,
                last_name=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "4":
            self.accessibility("Enter new middle name: ")
            value = self.get_accessible_input()

            response = super().updateUser(
                user,
                middle_name=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "5":
            self.accessibility("Enter new email: ")
            value = self.get_accessible_input()

            response = super().updateUser(
                user,
                email=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "6":
            self.accessibility("Enter new phone: ")
            value = self.get_accessible_input()

            response = super().updateUser(
                user,
                phone=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "7":
            self.accessibility("Enter new password: ")
            value = input()

            response = super().updateUser(
                user,
                password=value
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)
        elif option == "8":
            self.accessibility("Enter new username: ")
            username = self.get_accessible_input()
            self.accessibility("Enter new firstname: ")
            first_name = self.get_accessible_input()
            self.accessibility("Enter new lastname: ")
            last_name = self.get_accessible_input()
            self.accessibility("Enter new middlename: ")
            middle_name = self.get_accessible_input()
            self.accessibility("Enter email: ")
            email = self.get_accessible_input()
            self.accessibility("Enter new phone: ")
            phone = self.get_accessible_input()
            self.accessibility("Enter Password: ")
            password = input()
            if not all([username, first_name, last_name,middle_name,email,phone,password]):
                self.accessibility("[ERROR] Required fields cannot be blank.")
                return

            response = super().updateUser(
                user,
                username=username,
                first_name=first_name,
                last_name = last_name,
                middle_name = middle_name,
                email = email,
                phone = phone,
                password = password
            )
            if response["status"]:
                self.accessibility(response["message"])
                self.user_page(user)
            self.accessibility(response["message"])
            self.userUpdate(user)

        elif option == "0":
            return

        else:
            self.accessibility("Invalid option.")
            return

    def userDelete(self,user):
        response = self.deleteUser(user)
        if response["status"]:
            self.accessibility(response["message"])
            self.user_page(user)
        self.accessibility(response["message"])
        self.userDelete(user)

    def Registration(self,user):
        self.accessibility("\n========== SCHOOL REGISTRATION ==========")
        self.accessibility("1. Register as Student")
        self.accessibility("2. Register as Parent")

        self.accessibility("\nSelect registration type: ")
        choice = self.get_menu_option()

        if choice == "1":
            self.accessibility("\n========== STUDENT REGISTRATION ==========")

            self.accessibility("School Email: ")
            school_email = self.get_accessible_input()
            self.accessibility("Password: ")
            Password = input()

            self.accessibility("\n---------- STUDENT INFORMATION ----------")
            self.accessibility("First Name: ")
            first_name = self.get_accessible_input()
            self.accessibility("Last Name: ")
            last_name = self.get_accessible_input()
            self.accessibility("Middle Name: ")
            middle_name = self.get_accessible_input()
            self.accessibility("Gender: ")
            gender = self.get_accessible_input()
            self.accessibility("Date of Birth (YYYY-MM-DD): ")
            date_of_birth = self.get_accessible_input()
            self.accessibility("Student Email: ")
            email = self.get_accessible_input()
            self.accessibility("Phone Number: ")
            phone = self.get_accessible_input()
            self.accessibility("Address: ")
            address = self.get_accessible_input()

            self.accessibility("\n---------- PARENT INFORMATION ----------")
            self.accessibility("Parent Email: ")
            parent_email = self.get_accessible_input()


            response = self.registerSchoolUser(
                user, school_email, Password,
                first_name, last_name, middle_name,
                gender, date_of_birth, email, phone, address,
                parent_email
            )

            if response["status"]:
                self.accessibility(f"\n[SUCCESS] {response['message']}")
                self.accessibility(f"Admission Number: {response['admission_number']}")
            else:
                self.accessibility(f"\n[ERROR] {response['message']}")

            return response

        elif choice == "2":
            self.accessibility("\n========== PARENT REGISTRATION ==========")

            self.accessibility("School Email: ")
            school_email = self.get_accessible_input()
            self.accessibility("Password: ")
            Password = input()

            self.accessibility("\n---------- PARENT INFORMATION ----------")
            self.accessibility("First Name: ")
            first_name = self.get_accessible_input()
            self.accessibility("Last Name: ")
            last_name = self.get_accessible_input()
            self.accessibility("Parent Email: ")
            email = self.get_accessible_input()
            self.accessibility("Phone Number: ")
            phone = self.get_accessible_input()
            self.accessibility("Address: ")
            address = self.get_accessible_input()
            self.accessibility("Occupation: ")
            occupation = self.get_accessible_input()

            response = self.registerSchoolParent(
                user, school_email, Password,
                first_name, last_name, email, phone, address, occupation
            )

            if response["status"]:
                self.accessibility(f"\n[SUCCESS] {response['message']}")
            else:
                self.accessibility(f"\n[ERROR] {response['message']}")

            return response

        else:
            return {
                "status": False,
                "message": "Invalid registration choice"
            }

    def schoolUserLogin(self,user):
        self.accessibility("Enter school email: ")
        school_email = self.get_accessible_input()
        self.accessibility("Enter school password: ")
        password = input()
        response = self.loginSchoolUser(
            user, school_email, password,
            self.accessibility, self.get_menu_option
        )
        if response["status"]:
            self.accessibility(response["message"])
            from menus.school_dashboard_page import school_dashboard_page
            dashboard = self.share_accessibility(school_dashboard_page())
            dashboard.school_dashboard(response)
            return response
        self.accessibility(response["message"])
        return response

    def user_page(self,user):
        self.accessibility("""
              1.Register
              2.Login
              3.School Management
              4.Update User Information
              5.Delete User Account
              6.EDUVORIQ AI Assistant
              0.Logout
              """)
        self.accessibility("Enter option: ")
        option = self.get_menu_option()
        if option == "1":
            self.Registration(user)
        elif option == "2":
            self.schoolUserLogin(user)
            self.user_page(user)
        elif option == "3":
            from menus.school_page import school_page
            school = self.share_accessibility(school_page())
            school.school_menu(user)
            self.user_page(user)
        elif option == "4":
            self.userUpdate(user)
        elif option == "5":
            self.userDelete(user)
        elif option == "6":
            from menus.ai_assistant_page import ai_assistant_page
            assistant = self.share_accessibility(ai_assistant_page())
            assistant.chat()
            self.user_page(user)
        elif option == "0":
            from menus.main_page import main_menu
            main = self.share_accessibility(main_menu())
            main.main_menu()

