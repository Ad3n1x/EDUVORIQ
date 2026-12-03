from modules.user import User


class main_menu(User):
    def _menu_text(self):
        return (
            "WELCOME TO EDUVORIQ\n"
            "1. Create an account - for first-time users\n"
            "2. Log in - for users who already have an account\n"
            "3. About Eduvoriq\n"
            "4. Help and instructions\n"
            "A. Language and read-aloud options\n"
            "0. Exit"
        )

    def _show_help(self):
        print(
            """
            ---------------- HOW TO GET STARTED ----------------
            New to Eduvoriq?
              1. Choose 'Create an account'.
              2. Enter the details requested on the screen.
              3. After registration, choose 'Log in'.

            Already have an account?
              1. Choose 'Log in'.
              2. Enter your email address and password.

            You can return to this menu whenever you log out.
            Choose 0 whenever you want to close the program.
            ----------------------------------------------------
            """
        )

    def _menu_ai_assistance(self):
        """Offer optional translation and read-aloud support for this menu."""
        print("\nACCESSIBILITY OPTIONS")
        print("1. Translate the menu")
        print("2. Read the menu aloud")
        print("0. Back to the main menu")
        action = input("Choose an option: ").strip()

        if action == "0":
            return
        if action not in ("1", "2"):
            print("Please enter 1, 2, or 0.")
            return

        from modules.ai_services.manager import AIManager
        ai = AIManager()

        if action == "1":
            languages = ai.supported_languages()
            if not isinstance(languages, dict) or not languages or languages.get("status") is False:
                message = languages.get("message") if isinstance(languages, dict) else None
                print(message or "Translation is currently unavailable.")
                return

            print("\nChoose a language using its code:")
            for code, name in languages.items():
                if isinstance(name, str):
                    print(f"  {code} - {name}")

            target = input("\nLanguage code: ").strip().lower()
            if target not in languages or not isinstance(languages.get(target), str):
                print("That language code is not in the list. Please try again.")
                return

            result = ai.translate(self._menu_text(), "en", target)
            if isinstance(result, dict) and result.get("status"):
                print("\n--------------- TRANSLATED MENU ---------------")
                print(result.get("translated_text", "No translated text was returned."))
                print("------------------------------------------------")
            else:
                message = result.get("message") if isinstance(result, dict) else None
                print(message or "The menu could not be translated.")
        else:
            result = ai.speak(self._menu_text())
            if isinstance(result, dict) and not result.get("status"):
                print(result.get("message", "Read-aloud is currently unavailable."))
            elif result is None:
                # Some speech providers play audio without returning a response.
                pass
            elif not isinstance(result, dict):
                print("Read-aloud returned an unexpected response.")

    def createUser(self):
        print(
            """
            ---------------- CREATE YOUR ACCOUNT ----------------
            Enter your details below. Your information is used
            to create your Eduvoriq login.
            """
        )
        username = input("Choose a username: ").strip()
        email = input("Email address: ").strip()
        password = input("Create a password: ")
        first_name = input("First name: ").strip()
        last_name = input("Last name: ").strip()
        middle_name = input("Middle name (press Enter if none): ").strip()
        phone = input("Phone number: ").strip()

        if not all((username, email, password, first_name, last_name, phone)):
            print("\nPlease complete all required fields. Middle name is optional.")
            return

        response = self.registerUser(
            username, first_name, last_name, middle_name,
            email, phone, password
        )
        print("\n" + response.get("message", "Account registration could not be completed."))
        if response.get("status"):
            print("Next step: choose 'Log in' and use your email and password.")

    def LoginUser(self):
        print("\n---------------- LOG IN ----------------")
        email = input("Email address: ").strip()
        password = input("Password: ")
        if not email or not password:
            print("Enter both your email address and password.")
            return

        response = self.Login_account(email, password)
        if not isinstance(response, dict) or not response.get("status"):
            message = response.get("message") if isinstance(response, dict) else None
            print(message or "Login was unsuccessful. Check your details and try again.")
            return

        print(response.get("message", "Login successful."))
        from menus.user_page import user_page
        user_page().user_page(response["user"])

    def main_menu(self):
        while True:
            print(
                """
            ==================================================
                         WELCOME TO EDUVORIQ
                 Your school management and learning system
            ==================================================

              GET STARTED
              1. Create an account
                 New to Eduvoriq? Start here.

              2. Log in
                 Already registered? Continue here.

              MORE INFORMATION
              3. About Eduvoriq
              4. Help - show me how to get started

              ACCESSIBILITY
              A. Language and read-aloud options

              0. Exit
            ==================================================
            """
            )
            option = input("What would you like to do? ").strip().lower()

            if option == "1":
                self.createUser()
            elif option == "2":
                self.LoginUser()
            elif option == "3":
                print(
                    "\nEDUVORIQ brings school management and learning tools "
                    "together in one system."
                )
            elif option == "4":
                self._show_help()
            elif option == "a":
                self._menu_ai_assistance()
            elif option == "0":
                print("Thank you for using Eduvoriq. Goodbye.")
                break
            else:
                print("That option is not recognised. Choose 1, 2, 3, 4, A, or 0.")
