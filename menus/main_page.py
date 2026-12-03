from modules.user import User


class main_menu(User):
    MENU_ITEMS = [
        ("1", "Create an account", "New to Eduvoriq? Start here."),
        ("2", "Log in", "Already registered? Continue here."),
        ("3", "About Eduvoriq", ""),
        ("4", "Help - show me how to get started", ""),
        ("0", "Exit", ""),
    ]

    def _translate_text(self, ai, text, target):
        result = ai.translate(text, "en", target)
        if isinstance(result, dict) and result.get("status"):
            translated = result.get("translated_text")
            if isinstance(translated, str) and translated.strip():
                return translated.strip()
        return text

    def _translated_menu(self, ai, target):
        """Translate labels while keeping numeric command keys unchanged."""
        translated = []
        for key, label, hint in self.MENU_ITEMS:
            translated_label = self._translate_text(ai, label, target)
            translated_hint = self._translate_text(ai, hint, target) if hint else ""
            translated.append((key, translated_label, translated_hint))

        title = self._translate_text(ai, "WELCOME TO EDUVORIQ", target)
        subtitle = self._translate_text(
            ai, "Your school management and learning system", target
        )
        prompt = self._translate_text(ai, "What would you like to do?", target)
        accessibility = self._translate_text(ai, "Language and read-aloud options", target)
        return title, subtitle, translated, prompt, accessibility

    def _choose_menu_language(self):
        from modules.ai_services.manager import AIManager
        ai = AIManager()
        languages = ai.supported_languages()

        if not isinstance(languages, dict) or not languages or languages.get("status") is False:
            message = languages.get("message") if isinstance(languages, dict) else None
            print(message or "Translation is currently unavailable.")
            return None

        print("\nChoose your menu language:")
        for code, name in languages.items():
            if isinstance(name, str):
                print(f"  {code} - {name}")

        target = input("\nEnter language code (or 0 to cancel): ").strip().lower()
        if target == "0":
            return None
        if target not in languages or not isinstance(languages.get(target), str):
            print("That language code is not in the list.")
            return None

        # Confirm that the selected language can translate the menu before switching.
        test = ai.translate("Welcome to Eduvoriq", "en", target)
        if not isinstance(test, dict) or not test.get("status"):
            message = test.get("message") if isinstance(test, dict) else None
            print(message or "This language is not available for translation.")
            return None

        return target

    def _menu_ai_assistance(self):
        print("\nACCESSIBILITY OPTIONS")
        print("1. Change the menu language")
        print("2. Read the menu aloud")
        print("0. Back")
        action = input("Choose an option: ").strip()

        if action == "0":
            return None
        if action == "1":
            return self._choose_menu_language()
        if action == "2":
            from modules.ai_services.manager import AIManager
            result = AIManager().speak(
                "Welcome to Eduvoriq. Choose 1 to create an account, "
                "2 to log in, 3 for information, 4 for help, or 0 to exit."
            )
            if isinstance(result, dict) and not result.get("status"):
                print(result.get("message", "Read-aloud is currently unavailable."))
            return None

        print("Please enter 1, 2, or 0.")
        return None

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
        menu_language = None
        translated_menu = None
        while True:
            if menu_language:
                from modules.ai_services.manager import AIManager
                ai = AIManager()
                if translated_menu is None:
                    translated_menu = self._translated_menu(ai, menu_language)
                title, subtitle, items, prompt, accessibility = translated_menu
                print("\n" + "=" * 54)
                print(title.center(54))
                print(subtitle.center(54))
                print("=" * 54)
                for key, label, hint in items:
                    print(f"  {key}. {label}")
                    if hint:
                        print(f"     {hint}")
                print("  A. " + accessibility)
                print("=" * 54)
                option = input(prompt + " ").strip().lower()
            else:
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
                selected_language = self._menu_ai_assistance()
                if selected_language:
                    menu_language = selected_language
                    translated_menu = None
            elif option == "0":
                print("Thank you for using Eduvoriq. Goodbye.")
                break
            else:
                print("That option is not recognised. Please choose one of the displayed commands.")
