from database import connect
from modules import User
from menus.accessibility_page import accessibility_page
conn = connect()

class user_page(User,accessibility_page):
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

        option = input("Enter your option: ").strip()

        if option == "1":
            self.accessibility("Enter the new username: ")
            value = input().strip().casefold()
            response = super().updateUser(
                user,
                username=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "2":
            self.accessibility("Enter new first name: ")
            value = input().casefold().strip()
            response = super().updateUser(
                user,
                first_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "3":
            self.accessibility("Enter new last name: ")
            value = input().casefold().strip()
            response = super().updateUser(
                user,
                last_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "4":
            self.accessibility("Enter new middle name: ")
            value = input().casefold().strip()
            response = super().updateUser(
                user,
                middle_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "5":
            self.accessibility("Enter new email: ")
            value = input().casefold().strip()
            response = super().updateUser(
                user,
                email=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "6":
            self.accessibility("Enter new phone: ")
            value = input().strip().casefold()
            response = super().updateUser(
                user,
                phone=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "7":
            self.accessibility("Enter new password: ")
            value = input().strip().casefold()
            response = super().updateUser(
                user,
                password=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "8":
            self.accessibility("new username: ")
            username = input().strip().casefold()
            self.accessibility("Enter new firstname: ")
            first_name = input().strip().casefold()
            self.accessibility("Enter new lastname: ")
            last_name = input().strip().casefold()
            self.accessibility("Enter new middlename: ")
            middle_name = input().strip().casefold()
            self.accessibility("Enter email: ")
            email = input().strip().casefold()
            self.accessibility("Enter new phone: ")
            phone = input().strip().casefold()
            self.accessibility("Enter Password: ")
            password = input().strip().casefold()
            if not all([username, first_name, last_name,middle_name,email,phone,password]):
                print("[ERROR] Required fields cannot be blank.")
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
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)

        elif option == "0":
            return

        else:
            self.accessibility("Invalid option.")
            return

    def userDelete(self,user):
        response = self.deleteUser(user)
        if response["status"]:
            print(response["message"])
            self.user_page(user)
        print(response["message"])
        self.userDelete(user)

    def Registration(self,user):
        print("\n========== SCHOOL REGISTRATION ==========")
        print("1. Register as Student")
        print("2. Register as Parent")

        choice = input("\nSelect registration type: ")

        if choice == "1":
            print("\n========== STUDENT REGISTRATION ==========")

            school_email = input("School Email: ")
            Password = input("Password: ")

            print("\n---------- STUDENT INFORMATION ----------")
            first_name = input("First Name: ")
            last_name = input("Last Name: ")
            middle_name = input("Middle Name: ")
            gender = input("Gender: ")
            date_of_birth = input("Date of Birth (YYYY-MM-DD): ")
            email = input("Student Email: ")
            phone = input("Phone Number: ")
            address = input("Address: ")

            print("\n---------- PARENT INFORMATION ----------")
            parent_email = input("Parent Email: ")


            response = self.registerSchoolUser(
                user, school_email, Password,
                first_name, last_name, middle_name,
                gender, date_of_birth, email, phone, address,
                parent_email
            )

            if response["status"]:
                print("\n[SUCCESS]", response["message"])
                print("Admission Number:", response["admission_number"])
            else:
                print("\n[ERROR]", response["message"])

            return response

        elif choice == "2":
            print("\n========== PARENT REGISTRATION ==========")

            school_email = input("School Email: ")
            Password = input("Password: ")

            print("\n---------- PARENT INFORMATION ----------")
            first_name = input("First Name: ")
            last_name = input("Last Name: ")
            email = input("Parent Email: ")
            phone = input("Phone Number: ")
            address = input("Address: ")
            occupation = input("Occupation: ")

            response = self.registerSchoolParent(
                user, school_email, Password,
                first_name, last_name, email, phone, address, occupation
            )

            if response["status"]:
                print("\n[SUCCESS]", response["message"])
            else:
                print("\n[ERROR]", response["message"])

            return response

        else:
            return {
                "status": False,
                "message": "Invalid registration choice"
            }

    def schoolUserLogin(self,user):
        school_email = input("Enter school email: ")
        password = input("Enter school password: ")
        response = self.loginSchoolUser(user,school_email,password)
        if response["status"]:
            print(response["message"])
            return response
        print(response["message"])
        return response

    def user_page(self,user):
        print("""
              1.Register
              2.Login
              3.School Management
              4.Update User Information
              5.Delete User Account
              0.Logout
              """)
        option = input("Enter option: ")
        if option == "1":
            self.Registration(user)
        elif option == "2":
            self.schoolUserLogin(user)
        elif option == "3":
            from menus.school_page import school_page
            school = school_page()
            school.school_menu(user)
        elif option == "4":
            self.userUpdate(user)
        elif option == "5":
            self.userDelete(user)
        elif option == "0":
            from menus.main_page import main_menu
            main = main_menu()
            main.main_menu()

