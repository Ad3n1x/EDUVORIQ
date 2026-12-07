from modules.user import User


class main_menu(User):
    MENU_ITEMS = [
        ("1", "Create an account", "New to Eduvoriq? Start here."),
        ("2", "Log in", "Already registered? Continue here."),
        ("3", "About Eduvoriq", ""),
        ("4", "Help - show me how to get started", ""),
        ("5", "AI Chatbot", "Ask EDUVORIQ questions before logging in."),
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

    def _speak(self, text):
        """Read interface text aloud when the user enabled speech output."""
        if not getattr(self, "read_aloud", False) or not text:
            return
        result = self.ai.speak(text)
        if not isinstance(result, dict) or not result.get("status"):
            message = result.get("message") if isinstance(result, dict) else None
            print("[VOICE OUTPUT UNAVAILABLE]", message or "Continuing with text.")

    def _menu_input(self, prompt):
        """Use voice for menu commands when enabled, with keyboard fallback."""
        if getattr(self, "voice_input", False):
            self._speak(prompt)
            result = self.ai.record_and_transcribe(
                language=getattr(self, "menu_language", None)
            )
            if isinstance(result, dict) and result.get("status"):
                spoken = result.get("text", "").strip()
                if spoken:
                    print("\nRecognised:", spoken)
                    spoken = spoken.lower().strip()
                    spoken_numbers = {
                        "zero": "0", "one": "1", "first": "1",
                        "two": "2", "second": "2",
                        "three": "3", "third": "3",
                        "four": "4", "fourth": "4",
                        "five": "5", "fifth": "5"
                    }
                    return spoken_numbers.get(spoken, spoken)
            print("Voice input was not recognised. You can type your choice.")
        return input(prompt + " ").strip().lower()

    def _startup_setup(self):
        """Collect language and accessibility preferences before showing menus."""
        from modules.ai_services.manager import AIManager

        self.ai = AIManager()
        self.menu_language = None
        self.read_aloud = False
        self.voice_input = False

        print("""
==================================================
              EDUVORIQ STARTUP SETUP
==================================================
Choose your preferred language and accessibility
options. The main menu will appear after setup.
""")
        languages = self.ai.supported_languages()
        if isinstance(languages, dict) and languages and languages.get("status") is not False:
            print("Available languages:")
            for code, name in sorted(languages.items()):
                if isinstance(name, str):
                    print(f"  {code} - {name}")
        else:
            languages = {"en": "English"}
            print("Translation service unavailable; English is available.")

        target = input("Preferred language code (Enter for English): ").strip().lower()
        if target and target != "en":
            if target not in languages or not isinstance(languages.get(target), str):
                print("Language not recognised. English will be used.")
            else:
                test = self.ai.translate("Welcome to Eduvoriq", "en", target)
                if isinstance(test, dict) and test.get("status"):
                    self.menu_language = target
                else:
                    print("Translation is unavailable for that language. English will be used.")

        print("\nAccessibility preferences:")
        read_choice = input("Should EDUVORIQ read prompts and menu options aloud? (y/N): ").strip().lower()
        self.read_aloud = read_choice in ("y", "yes")
        if self.read_aloud and not self.ai.is_enabled("text_to_speech"):
            print("Text-to-speech is disabled. Menu text will be displayed normally.")
            self.read_aloud = False

        voice_choice = input("Would you like to speak your menu choices instead of typing? (y/N): ").strip().lower()
        self.voice_input = voice_choice in ("y", "yes")
        if self.voice_input and not self.ai.is_enabled("speech_to_text"):
            print("Speech recognition is disabled. Keyboard input will be used.")
            self.voice_input = False

        if self.read_aloud:
            self._speak("Startup setup is complete. Welcome to Eduvoriq.")
        return self.menu_language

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
        # Complete language and accessibility setup before displaying the menu.
        menu_language = self._startup_setup()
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
                get_started, more_information = translated_sections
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

              5. {item_text['5'][0]}
                 {item_text['5'][1]}

              0. {item_text['0'][0]}
            ==================================================
                    """
                )
                self._speak("\n".join([
                    title, subtitle, get_started,
                    item_text["1"][0], item_text["1"][1],
                    item_text["2"][0], item_text["2"][1],
                    more_information, item_text["3"][0],
                    item_text["4"][0], item_text["5"][0],
                    item_text["5"][1], item_text["0"][0]
                ]))
                option = self._menu_input(prompt)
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

              5. AI Chatbot
                 Ask EDUVORIQ questions before logging in.

              0. Exit
            ==================================================
                    """
                )
                self._speak(
                    "Welcome to Eduvoriq. Your school management and learning system. "
                    "Get started. 1. Create an account. 2. Log in. "
                    "More information. 3. About Eduvoriq. "
                    "4. Help. 5. AI Chatbot. 0. Exit."
                )
                option = self._menu_input("What would you like to do?")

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
            elif option == "5":
                from menus.ai_page import ai_page
                ai_page(role="general").chatbot()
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
