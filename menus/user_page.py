from database import connect
from modules import User

conn = connect()

class user_page(User):
    def __init__(self):
        self.conn = conn
        self.mycursor = self.conn.cursor(dictionary=True)
        
    def userUpdate(self,user):

        print("""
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
            value = input("Enter the new username: ").strip()
            response = self.userUpdate(
                user,
                username=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "2":
            value = input("Enter new first name: ").strip()
            response = self.userUpdate(
                user,
                first_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "3":
            value = input("Enter new last name: ").strip()

            response = self.userUpdate(
                user,
                last_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "4":
            value = input("Enter new middle name: ").strip()

            response = self.userUpdate(
                user,
                middle_name=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "5":
            value = input("Enter new email: ").strip()

            response = self.userUpdate(
                user,
                email=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)            
        elif option == "6":
            value = input("Enter new phone: ").strip()

            response = self.userUpdate(
                user,
                phone=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "7":
            value = input("Enter new password: ").strip()

            response = self.userUpdate(
                user,
                password_hash=value
            )
            if response["status"]:
                print(response["message"])
                self.user_page(user)
            print(response["message"])
            self.userUpdate(user)
        elif option == "6":
            username = input("Enter new username: ").strip()
            first_name = input("Enter new firstname: ").strip()
            last_name = input("Enter new lastname: ").strip()
            middle_name = input("Enter new middlename: ").strip()
            email = input("Enter email: ")
            phone = input("Enter new phone: ")
            password = input("Enter Password: ")
            if not all([username, first_name, last_name,middle_name,email,phone,password]):
                print("[ERROR] Required fields cannot be blank.")
                return

            response = self.userUpdate(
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
            print("Invalid option.")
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
            parent_first_name = input("Parent First Name: ")
            parent_last_name = input("Parent Last Name: ")
            parent_email = input("Parent Email: ")
            parent_phone = input("Parent Phone: ")
            parent_address = input("Parent Address: ")
            occupation = input("Parent Occupation: ")

            response = self.registerSchoolUser(
                user, school_email, Password,
                first_name, last_name, middle_name,
                gender, date_of_birth, email, phone, address,
                parent_first_name, parent_last_name,
                parent_email, parent_phone, parent_address, occupation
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
        school = response["school"]
        school_users = response["school_users"]
        if response["status"]:
            print(response["message"])
            pass
        print(response["message"])
        self.schoolUserLogin(user)    
    
    def user_page(self,user):
        print("""
              1.Register 
              2.Login 
              3.School Management
              4.Update User Information
              5.Delete User Account
              6.AI Services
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
        elif option == "6":
            from menus.ai_page import ai_page
            ai_menu = ai_page(role="user")
            ai_menu.menu()
            self.user_page(user)
        elif option == "0":
            from menus.main_page import main_menu
            main = main_menu()
            main.main_menu()
            
            