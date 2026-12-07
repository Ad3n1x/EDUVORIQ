from modules.user import User


class main_menu(User):
    MENU_ITEMS = [
        ("1", "Create an account", "New to Eduvoriq? Start here."),
        ("2", "Log in", "Already registered? Continue here."),
        ("3", "About Eduvoriq", ""),
        ("4", "Help - show me how to get started", ""),
        ("5", "AI Chatbot", "Ask EDUVORIQ questions before logging in."),
        ("6", "Speech to Text", "Turn spoken words into text."),
        ("7", "Text to Speech", "Read typed text aloud."),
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
        return title, subtitle, translated, prompt

    def _choose_menu_language(self):
        """Ask for the interface language before displaying the main menu."""
        print(
            """
            ==========================================
                    EDUVORIQ LANGUAGE SETUP
            ==========================================
            Choose the language for the main menu.
            Press Enter to continue in English.
            """
        )

        from modules.ai_services.manager import AIManager
        ai = AIManager()
        languages = ai.supported_languages()

        if not isinstance(languages, dict) or not languages or languages.get("status") is False:
            message = languages.get("message") if isinstance(languages, dict) else None
            print(message or "Translation is unavailable. English will be used.")
            return None

        print("\nAvailable languages:")
        for code, name in languages.items():
            if isinstance(name, str):
                print(f"  {code} - {name}")

        target = input(
            "\nLanguage code (press Enter for English): "
        ).strip().lower()

        if not target or target == "en":
            return None

        if target not in languages or not isinstance(languages.get(target), str):
            print("Language code not recognised. English will be used.")
            return None

        test = ai.translate("Welcome to Eduvoriq", "en", target)
        if not isinstance(test, dict) or not test.get("status"):
            message = test.get("message") if isinstance(test, dict) else None
            print(message or "Translation failed. English will be used.")
            return None

        return target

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
        # Select the language before displaying the menu.
        menu_language = self._choose_menu_language()
        translated_menu = None
        translated_sections = None

        if menu_language:
            from modules.ai_services.manager import AIManager
            ai = AIManager()
            translated_menu = self._translated_menu(ai, menu_language)
            translated_sections = (
                self._translate_text(ai, "GET STARTED", menu_language),
                self._translate_text(ai, "MORE INFORMATION", menu_language),
            )

        while True:
            if translated_menu is not None and translated_sections is not None:
                title, subtitle, items, prompt = translated_menu
                get_started, more_information, ai_tools = translated_sections
                item_text = {key: (label, hint) for key, label, hint in items}
                print(
                    f"""
            ==================================================
                         {title}
                 {subtitle}
            ==================================================

              {get_started}
              1. {item_text['1'][0]}
                 {item_text['1'][1]}

              2. {item_text['2'][0]}
                 {item_text['2'][1]}

              {more_information}
              3. {item_text['3'][0]}
              4. {item_text['4'][0]}

              {ai_tools}
              5. {item_text['5'][0]}
                 {item_text['5'][1]}
              6. {item_text['6'][0]}
                 {item_text['6'][1]}
              7. {item_text['7'][0]}
                 {item_text['7'][1]}

              0. {item_text['0'][0]}
            ==================================================
                    """
                )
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

              AI TOOLS
              5. AI Chatbot
                 Ask EDUVORIQ questions before logging in.
              6. Speech to Text
                 Turn spoken words into text.
              7. Text to Speech
                 Read typed text aloud.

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
                about = (
                    "EDUVORIQ brings school management and learning tools "
                    "together in one system."
                )
                if menu_language:
                    from modules.ai_services.manager import AIManager
                    about = self._translate_text(AIManager(), about, menu_language)
                print("\n" + about)
            elif option == "4":
                self._show_help()
            elif option in {"5", "6", "7"}:
                from menus.ai_page import ai_page
                ai_tools = ai_page(role="general")
                if option == "5":
                    ai_tools.chatbot()
                elif option == "6":
                    ai_tools.speech_to_text()
                elif option == "7":
                    ai_tools.text_to_speech()
            elif option == "0":
                goodbye = "Thank you for using Eduvoriq. Goodbye."
                if menu_language:
                    from modules.ai_services.manager import AIManager
                    goodbye = self._translate_text(AIManager(), goodbye, menu_language)
                print(goodbye)
                break
            else:
                error = (
                    "That option is not recognised. Please choose one of the "
                    "displayed commands."
                )
                if menu_language:
                    from modules.ai_services.manager import AIManager
                    error = self._translate_text(AIManager(), error, menu_language)
                print(error)
