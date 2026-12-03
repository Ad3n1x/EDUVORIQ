from modules.user import User


class main_menu(User):
    def _menu_text(self):
        return (
            "HYBRID SMS + LMS\n"
            "1. Create User Account\n"
            "2. Login\n"
            "3. About System\n"
            "4. Help\n"
            "0. Exit"
        )

    def _menu_ai_assistance(self):
        """Offer optional language and reading support for the main menu only."""
        choice = input(
            "\nWould you like this menu translated or read aloud? "
            "[y/N]: "
        ).strip().lower()

        if choice not in ("y", "yes"):
            return

        print("\n1. Translate this menu\n2. Read this menu aloud\n0. Back")
        action = input("Choose assistance: ").strip()

        from modules.ai_services.manager import AIManager
        ai = AIManager()

        if action == "1":
            languages = ai.supported_languages()
            if not isinstance(languages, dict) or not languages:
                print("Translation languages are currently unavailable.")
                return

            if languages.get("status") is False:
                print(languages.get("message", "Translator is unavailable."))
                return

            print("\nAvailable languages:")
            for code, name in languages.items():
                if isinstance(name, str):
                    print(f"{code}: {name}")

            target = input("Enter target language code (e.g. yo, ha, fr): ").strip().lower()
            if target not in languages:
                print("That language is not in the available language catalogue.")
                return

            result = ai.translate(
                self._menu_text(),
                "en",
                target
            )
            if isinstance(result, dict) and result.get("status"):
                print("\n--- Translated menu ---")
                print(result.get("translated_text", ""))
            else:
                message = result.get("message", "Translation failed.") if isinstance(result, dict) else "Translation failed."
                print(f"Could not translate the menu: {message}")

        elif action == "2":
            result = ai.speak(self._menu_text())
            if isinstance(result, dict) and not result.get("status"):
                print(result.get("message", "Text-to-speech is unavailable."))
            elif not isinstance(result, dict):
                print("Text-to-speech returned an unexpected response.")

        elif action != "0":
            print("Invalid assistance option.")

    def createUser(self):
        username = input("Enter username: ")
        email = input("Enter email: ")
        password = input("Enter password: ")
        first_name = input("Enter First Name: ")
        last_name = input("Enter last name: ")
        middle_name = input("Enter middle name: ")
        phone = input("Enter phone: ")
        create = self.registerUser(
            username, first_name, last_name, middle_name,
            email, phone, password
        )
        if create["status"]:
            print(create["message"])
            self.main_menu()
        else:
            print(create["message"])

    def LoginUser(self):
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        login = self.Login_account(email, password)
        if login["status"]:
            print(login["message"])
            user_record = login["user"]
            from menus.user_page import user_page
            user_menu = user_page()
            user_menu.user_page(user_record)
        else:
            print(login["message"])
            self.LoginUser()

    def main_menu(self):
        print(
            """
            ========================================
                HYBRID SMS + LMS
            ========================================
            1. Create User Account
            2. Login
            3. About System
            4. Help
            0. Exit
            ========================================
            """
        )
        self._menu_ai_assistance()
        option = input("\nEnter your option: ").strip()

        if option == "1":
            self.createUser()
        elif option == "2":
            self.LoginUser()
        elif option == "3":
            print("About System")
            self.main_menu()
        elif option == "4":
            print("Help")
            self.main_menu()
        elif option == "0":
            print("Exiting...")
            exit()
        else:
            print("Invalid option.")
            self.main_menu()
