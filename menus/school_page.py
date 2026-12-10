from modules import User
from database import connect
from menus.accessibility_page import accessibility_page

conn = connect()

class school_page(User, accessibility_page):
    def Schoolregister(self, user):
        self.accessibility("Register School")
        self.accessibility("Enter School Name: ")
        school_name = self.get_accessible_input()
        self.accessibility("Enter School Email: ")
        school_email = self.get_accessible_input()
        self.accessibility("Enter School Phone: ")
        school_phone = self.get_accessible_input()
        self.accessibility("Enter School Address: ")
        school_address = self.get_accessible_input()
        self.accessibility("Enter User Password: ")
        password = input()

        password_valid = self.password_validation(password)
        if not password_valid:
            return {
                "status": False,
                "message": "Invalid Password"
            }

        result = self.registerSchool(
            school_name, password, school_email, school_phone, school_address, "active"
        )

        if not result["status"]:
            self.accessibility(result["message"])
            return result

        result = self.createSchoolAdministrator(user, school_email, password)

        if result["status"]:
            self.accessibility(result["message"])
            from menus.user_page import user_page
            user_menu = self.share_accessibility(user_page())
            user_menu.user_page(user)
        else:
            self.accessibility(result["message"])

        return result

    def SchoolUpdate(self):
        self.accessibility("""
        1. School name
        2. School Email
        3. School Phone
        4. School Address
        8. All Information
        0. Back
        """)

        self.accessibility("Enter your option: ")
        option = self.get_menu_option()

        if option == "1":
            self.accessibility("Enter the new school name: ")
            value = self.get_accessible_input()
            response = self.updateSchool(school_name=value)

        elif option == "2":
            self.accessibility("Enter new school email: ")
            value = self.get_accessible_input()
            response = self.updateSchool(email=value)

        elif option == "3":
            self.accessibility("Enter new school phone: ")
            value = self.get_accessible_input()
            response = self.updateSchool(phone=value)

        elif option == "4":
            self.accessibility("Enter new school address: ")
            value = self.get_accessible_input()
            response = self.updateSchool(address=value)

        elif option == "8":
            self.accessibility("Enter new school name: ")
            school_name = self.get_accessible_input()
            self.accessibility("Enter new school email: ")
            school_email = self.get_accessible_input()
            self.accessibility("Enter new school phone: ")
            school_phone = self.get_accessible_input()
            self.accessibility("Enter new school address: ")
            school_address = self.get_accessible_input()

            if not all([school_name, school_email, school_phone, school_address]):
                self.accessibility("[ERROR] Required fields cannot be blank.")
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
            self.accessibility("Invalid option.")
            return

        self.accessibility(response["message"])

        if response["status"]:
            self.school_menu(user=None)
        else:
            self.SchoolUpdate()

    def DeleteSchool(self):
        self.accessibility("Enter the school email: ")
        school_email = self.get_accessible_input()
        result = self.deleteSchool(school_email)

        self.accessibility(result["message"])

        if result["status"]:
            return

        self.DeleteSchool()

    def school_menu(self, user):
        self.accessibility("""
        ========================================
                 EDUVORIQ
        ========================================
        1. Register School
        2. Update School Information
        3. Delete School Information
        4. About System
        0. Exit
        ========================================
        """)

        self.accessibility("Enter your option: ")
        option = self.get_menu_option()

        if option == "1":
            self.Schoolregister(user)

        elif option == "2":
            self.SchoolUpdate()

        elif option == "3":
            self.DeleteSchool()

        elif option == "4":
            self.accessibility("About System")

        elif option == "0":
            from menus.user_page import user_page
            user_menu = self.share_accessibility(user_page())
            user_menu.user_page(user)
