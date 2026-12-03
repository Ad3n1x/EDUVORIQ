from modules import User

class school_page(User):
    def Schoolregister(self, user):
        print("Register School")
        school_name = input("Enter School Name: ")
        school_email = input("Enter School Email: ")
        school_phone = input("Enter School Phone: ")
        school_address = input("Enter School Address: ")
        password = input("Enter User Password: ")
        status = "active"

        password_valid = self.password_validation(password)
        if not password_valid:
            return {
                "status": False,
                "message": "Invalid Password"
            }

        result = self.registerSchool(
            school_name,
            password,
            school_email, school_phone, school_address,
            status
        )

        if not result["status"]:
            print(result["message"])
            return result

        result = self.createSchoolAdministrator(user, school_email, password)

        if result["status"]:
            print(result["message"])
            from menus.user_page import user_page
            user_menu = user_page()
            user_menu.user_page(user)
        else:
            print(result["message"])

        return result

    def SchoolUpdate(self):
        print("""
        1. School name
        2. School Email
        3. School Phone
        4. School Address
        8. All Information
        0. Back
        """)

        option = input("Enter your option: ").strip()

        if option == "1":
            value = input("Enter the new school name: ").strip()
            response = self.updateSchool(school_name=value)

        elif option == "2":
            value = input("Enter new school email: ").strip()
            response = self.updateSchool(email=value)

        elif option == "3":
            value = input("Enter new school phone: ").strip()
            response = self.updateSchool(phone=value)

        elif option == "4":
            value = input("Enter new school address: ").strip()
            response = self.updateSchool(address=value)

        elif option == "8":
            school_name = input("Enter new school name: ").strip()
            school_email = input("Enter new school email: ").strip()
            school_phone = input("Enter new school phone: ").strip()
            school_address = input("Enter new school address: ").strip()

            if not all([school_name, school_email, school_phone, school_address]):
                print("[ERROR] Required fields cannot be blank.")
                return

            response = self.updateSchool(
                school_name=school_name,
                email=school_email,
                phone=school_phone,
                address=school_address
            )

        elif option == "0":
            return

        else:
            print("Invalid option.")
            return

        print(response["message"])

        if response["status"]:
            self.school_menu(user=None)
        else:
            self.SchoolUpdate()

    def DeleteSchool(self):
        school_email = input("Enter the school email: ")
        result = self.deleteSchool(school_email)

        print(result["message"])

        if result["status"]:
            return

        self.DeleteSchool()

    def school_menu(self, user):
        print("""
        ========================================
                 EDUVORIQ
        ========================================
        1. Register School
        2. Update School Information
        3. Delete School Information
        4. About System
        5. AI Services (Translator & Speech-to-Text)
        0. Exit
        ========================================
        """)

        option = input("Enter your option: ")

        if option == "1":
            self.Schoolregister(user)

        elif option == "2":
            self.SchoolUpdate()

        elif option == "3":
            self.DeleteSchool()

        elif option == "4":
            print("About System")

        elif option == "5":
            from menus.ai_page import ai_page
            ai_menu = ai_page(role="school_admin")
            ai_menu.menu()
            self.school_menu(user)

        elif option == "0":
            from menus.user_page import user_page
            user_menu = user_page()
            user_menu.user_page(user)
