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

            print(tts_prompt, end="")
            self.tts = input().strip().casefold()

            response = self.translator.translate(
                "Do you want to use voice input (yes/no): ",
                self.language
            )

            if response["status"]:
                voice_prompt = response["trans_text"]
            else:
                print(response["message"])
                voice_prompt = "Do you want to use voice input (yes/no): "

            print(voice_prompt, end="")
            self.voice_input = input().strip().casefold()
            self.accessibility_setup = True

        response = self.translator.translate(text, self.language)

        if response["status"]:
            text = response["trans_text"]
        else:
            print(response["message"])

        print(text)

        if self.tts in ("yes", "y"):
            pyttsx3.speak(text)

    def get_menu_option(self):
        if self.voice_input not in ("yes", "y"):
            return input().strip()

        from modules.accessibility import speech_to_text

        if not hasattr(self, "stt"):
            self.stt = speech_to_text()

        try:
            spoken_text, detected_language = self.stt.speech_to_text()
            print(f"You said: {spoken_text}")

            option = spoken_text.strip().casefold().strip(" .,!?:;")
            number_words = {
                "zero": "0",
                "oh": "0",
                "one": "1",
                "two": "2",
                "to": "2",
                "too": "2",
                "three": "3",
                "four": "4"
            }

            option = option.removeprefix("option ").removeprefix("number ")
            return number_words.get(option, option)

        except Exception as e:
            print(f"Voice input failed: {e}")
            return input("Please enter your option using the keyboard: ").strip()

    def createUser(self):
        self.accessibility("Enter username: ")
        username = input()

        self.accessibility("Enter email: ")
        email = input()

        self.accessibility("Enter password: ")
        password = input()

        self.accessibility("Enter First Name: ")
        first_name = input()

        self.accessibility("Enter last name: ")
        last_name = input()

        self.accessibility("Enter middle name: ")
        middle_name = input()

        self.accessibility("Enter phone: ")
        phone = input()

        create = self.registerUser(
            username, first_name, last_name,
            middle_name, email, phone, password
        )

        self.accessibility(create["message"])

        if create["status"]:
            self.main_menu()

    def LoginUser(self):
        self.accessibility("Enter your email: ")
        email = input()

        self.accessibility("Enter your password: ")
        password = input()

        login = self.Login_account(email, password)

        self.accessibility(login["message"])

        if login["status"]:
            user = login["user"]
            from menus.user_page import user_page
            page = user_page()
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
