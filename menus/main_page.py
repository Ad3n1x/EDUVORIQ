from modules.user import User
import pyttsx3


class main_menu(User):
    def accessibility(self, text):
        from modules.accessibility import translate

        if not hasattr(self, "accessibility_setup"):
            self.translator = translate()

            self.language = input("""What Language Do You Want:
            en for English
            ar for Arabic
            es for Spanish
            it for Italian
            de for German
            fr for French

            Enter language code: """).strip().casefold()

            response = self.translator.translate(
                "Do you want it to be read aloud (yes/no): ",
                self.language
            )

            if response["status"]:
                tts_prompt = response["trans_text"]
            else:
                print(response["message"])
                tts_prompt = "Do you want it to be read aloud (yes/no): "

            self.tts = input(tts_prompt).strip().casefold()
            self.accessibility_setup = True

        response = self.translator.translate(text, self.language)

        if response["status"]:
            text = response["trans_text"]
        else:
            print(response["message"])

        if self.tts in ("yes", "y"):
            pyttsx3.speak(text)

        return text

    def createUser(self):
        username = input(self.accessibility("Enter username: "))
        email = input(self.accessibility("Enter email: "))
        password = input(self.accessibility("Enter password: "))
        first_name = input(self.accessibility("Enter First Name: "))
        last_name = input(self.accessibility("Enter last name: "))
        middle_name = input(self.accessibility("Enter middle name: "))
        phone = input(self.accessibility("Enter phone: "))

        create = self.registerUser(
            username, first_name, last_name,
            middle_name, email, phone, password
        )

        if create["status"]:
            print(self.accessibility(create["message"]))
            self.main_menu()
        else:
            print(self.accessibility(create["message"]))

    def LoginUser(self):
        email = input(self.accessibility("Enter your email: "))
        password = input(self.accessibility("Enter your password: "))

        login = self.Login_account(email, password)

        if login["status"]:
            self.accessibility(print(login["message"]))
            user = login["user"]
            from menus.user_page import user_page
            page = user_page()
            page.user_page(user)
        else:
            print(login["message"])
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
        print(self.accessibility(text))
        option = input(self.accessibility("Enter your option: "))

        if option == "1":
            self.createUser()
        elif option == "2":
            self.LoginUser()
        elif option == "3":
            print("About System")
        elif option == "0":
            print("Exiting...")
            exit()
