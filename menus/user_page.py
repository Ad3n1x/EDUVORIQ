from modules import User


class user_page(User):
    def __init__(self):
        super().__init__()

    def userUpdateMenu(self, user):
        fields = {
            "1": ("first_name", "Enter new first name: "),
            "2": ("last_name", "Enter new last name: "),
            "3": ("middle_name", "Enter new middle name: "),
            "4": ("email", "Enter new email: "),
            "5": ("phone", "Enter new phone: "),
            "6": ("password", "Enter new password: "),
        }
        print("""
        UPDATE USER INFORMATION
        1. First name
        2. Last name
        3. Middle name
        4. Email
        5. Phone
        6. Password
        0. Back
        """)
        option = input("Enter your option: ").strip()
        if option == "0":
            return
        field = fields.get(option)
        if field is None:
            print("Invalid option.")
            return
        field_name, prompt = field
        value = input(prompt).strip()
        if not value:
            print("[ERROR] This field cannot be blank.")
            return
        response = self.updateUser(user, **{field_name: value})
        print(response.get("message", "Unable to update user information."))
        if response.get("status"):
            self.user_page(user)

    def userDelete(self, user):
        response = self.deleteUser(user)
        print(response.get("message", "Unable to delete user account."))
        if response.get("status") is True:
            from menus.main_page import main_menu
            main_menu().main_menu()

    def Registration(self, user):
        print("\n========== SCHOOL REGISTRATION ==========")
        print("1. Register as Student")
        print("2. Register as Parent")
        choice = input("\nSelect registration type: ").strip()

        if choice == "1":
            print("\n========== STUDENT REGISTRATION ==========")
            school_email = input("School Email: ").strip()
            password = input("Password: ").strip()
            print("\n---------- STUDENT INFORMATION ----------")
            first_name = input("First Name: ").strip()
            last_name = input("Last Name: ").strip()
            middle_name = input("Middle Name: ").strip()
            gender = input("Gender: ").strip()
            date_of_birth = input("Date of Birth (YYYY-MM-DD): ").strip()
            email = input("Student Email: ").strip()
            phone = input("Phone Number: ").strip()
            address = input("Address: ").strip()
            parent_email = input("Parent Email (must be registered by the school): ").strip()

            response = self.registerSchoolUser(
                user, school_email, password, first_name, last_name,
                middle_name, gender, date_of_birth, email, phone,
                address, parent_email
            )
            if response.get("status"):
                print("\n[SUCCESS]", response.get("message"))
                if response.get("admission_number"):
                    print("Admission Number:", response["admission_number"])
            else:
                print("\n[ERROR]", response.get("message", "Registration failed."))
            return response

        if choice == "2":
            print("\n========== PARENT REGISTRATION ==========")
            school_email = input("School Email: ").strip()
            password = input("Password: ").strip()
            first_name = input("First Name: ").strip()
            last_name = input("Last Name: ").strip()
            email = input("Parent Email: ").strip()
            phone = input("Phone Number: ").strip()
            address = input("Address: ").strip()
            occupation = input("Occupation: ").strip()

            response = self.registerSchoolParent(
                user, school_email, password, first_name, last_name,
                email, phone, address, occupation
            )
            print(
                "\n[SUCCESS] " if response.get("status") else "\n[ERROR] ",
                response.get("message", "Registration failed.")
            )
            return response

        print("[ERROR] Invalid registration choice.")
        return {"status": False, "message": "Invalid registration choice"}

    def schoolUserLogin(self, user):
        school_email = input("Enter school email: ").strip()
        password = input("Enter school password: ").strip()
        response = self.loginSchoolUser(user, school_email, password)
        if not isinstance(response, dict) or not response.get("status"):
            message = response.get("message") if isinstance(response, dict) else None
            print(message or "School login failed.")
            return response

        print(response.get("message", "School login successful."))
        return response

    def user_page(self, user):
        print("""
        1. Register
        2. Login
        3. School Management
        4. Update User Information
        5. Delete User Account
        6. AI Services
        0. Logout
        """)
        option = input("Enter option: ").strip()
        if option == "1":
            self.Registration(user)
            self.user_page(user)
        elif option == "2":
            self.schoolUserLogin(user)
            self.user_page(user)
        elif option == "3":
            from menus.school_page import school_page
            school_page().school_menu(user)
            self.user_page(user)
        elif option == "4":
            self.userUpdateMenu(user)
        elif option == "5":
            self.userDelete(user)
        elif option == "6":
            from menus.ai_page import ai_page
            ai_page(role="user").menu()
            self.user_page(user)
        elif option == "0":
            from menus.main_page import main_menu
            main_menu().main_menu()
        else:
            print("Invalid option.")
            self.user_page(user)
