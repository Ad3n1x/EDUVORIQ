from modules.user import User
import pyttsx3
class main_menu(User):
    def createUser(self):
        tts = input("Do you want it to be read aloud(yes/no): ")
        if tts == "yes":
            # pyttsx3.speak()
            pass
        username = self.accessibility("Enter username: ")
        email = self.accessibility("Enter email: ")
        password = self.accessibility("Enter password: ")
        first_name = self.accessibility("Enter First Name: ")
        last_name = self.accessibility("Enter last name: ")
        middle_name = self.accessibility("Enter middle name: ")
        phone = self.accessibility("Enter phone: ")
        create = self.registerUser(username,first_name,last_name,middle_name,email,phone,password)
        if create["status"]:
            print(self.accessibility(create["message"]))
            self.main_menu()
        else:
            print(self.accessibility(create["message"]))

    def LoginUser(self):
        email = self.accessibility("Enter Email: ")
        password = self.accessibility("Enter your password: ")
        login = self.Login_account(email,password)
        if login["status"]:
            self.accessibility(print(login["message"]))
            user = login["user"]
            from menus.user_page import user_page
            page = user_page()
            page.user_page(user)
        else:
            print(login["message"])
            self.LoginUser()

    def accessibility(self,text):
        from modules.accessibility import translate
        if not hasattr(self,"accessibility_setup"):
            self.second_language = input("""What Language Do You Want:
            en for English
            ar for Arabic
            es for Spanish
            it for Italian
            de for German
            fr for French

            Enter language code: """).strip().casefold()

            trans = translate()
            response = trans.translate(text, self.second_language)
            self.tts = trans.translate("Do you want it to be read aloud (yes/no): ",self.second_language).strip().casefold()
            if response["status"]:
                message = response["trans_text"]
                print(message)
            else:
                print(response["message"])
            if self.tts == "yes":
                pyttsx3.speak(message)
            return message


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
        option = self.accessibility("Enter your option: ")
        if option == "1":
            self.createUser()
        elif option == "2":
            self.LoginUser()
        elif option == "3":
            print("About System")
        elif option == "0":
            print("Exiting...")
            exit()
