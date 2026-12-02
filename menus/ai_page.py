from modules.ai_services.manager import AIManager


class ai_page:
    def __init__(self, school=None, role=None):
        self.school = school or {}
        self.role = self._role_code(role)
        self.school_name = (
            self.school.get("school_name")
            or self.school.get("name")
            or "Active school"
        )
        self.ai = AIManager()
        self.history = []

    @staticmethod
    def _role_code(role):
        if isinstance(role, dict):
            role = (
                role.get("role_code")
                or role.get("role_name")
                or role.get("name")
            )
        return str(role or "general").strip().lower().replace(" ", "_")

    def chatbot(self):
        print("\n========== EDUVORIQ AI CHAT ==========")
        print("Type /exit to return.")

        while True:
            message = input("\nYou: ").strip()

            if message.lower() in {"/exit", "exit", "0"}:
                return

            if not message:
                continue

            result = self.ai.chatbot(
                message,
                history=self.history,
                provider="auto",
                role=self.role,
                school_name=self.school_name
            )

            if result.get("status"):
                answer = result["response"]
                print(
                    f"\nEDUVORIQ AI ({result.get('provider', 'AI')}):\n"
                    f"{answer}"
                )

                self.history.extend([
                    {"role": "user", "content": message},
                    {"role": "assistant", "content": answer}
                ])

                self.history = self.history[-24:]
            else:
                print("[ERROR]", result.get("message"))

    def translate(self):
        print("\n========== TRANSLATION ==========")

        languages = self.ai.supported_languages()

        if not isinstance(languages, dict) or not languages:
            print("No translation language packages are installed.")
            return

        for code, name in sorted(languages.items()):
            print(f"{code}: {name}")

        source = input("\nSource language code: ").strip()
        target = input("Target language code: ").strip()
        text = input("Text to translate: ").strip()

        result = self.ai.translate(text, source, target)

        if result.get("status"):
            print("\nTranslation:", result.get("translated_text"))
        else:
            print("[ERROR]", result.get("message"))

    def speech_to_text(self):
        print("\n========== SPEECH TO TEXT ==========")

        try:
            duration = int(
                input("Recording duration in seconds (default 5): ") or "5"
            )

            if duration <= 0 or duration > 120:
                print("Duration must be between 1 and 120 seconds.")
                return

        except ValueError:
            print("Invalid duration.")
            return

        language = input(
            "Language code (blank for automatic detection): "
        ).strip() or None

        print("Recording...")

        result = self.ai.record_and_transcribe(
            duration=duration,
            language=language
        )

        if result.get("status"):
            print("\nTranscription:", result.get("text"))
        else:
            print("[ERROR]", result.get("message"))

    def text_to_speech(self):
        print("\n========== TEXT TO SPEECH ==========")

        text = input("Enter text: ").strip()

        if not text:
            print("Text cannot be empty.")
            return

        result = self.ai.speak(text)

        if not result.get("status"):
            print("[ERROR]", result.get("message"))

    def save_speech(self):
        text = input("Enter text: ").strip()

        if not text:
            print("Text cannot be empty.")
            return

        filename = input(
            "Output filename (default speech.wav): "
        ).strip() or "speech.wav"

        result = self.ai.save_speech(
            text,
            output_file=filename
        )

        if result.get("status"):
            print("Audio saved:", result.get("file"))
        else:
            print("[ERROR]", result.get("message"))

    def menu(self):
        while True:
            print(f"""
            ========== EDUVORIQ AI SERVICES ==========
            School: {self.school_name}
            Role: {self.role}
            ------------------------------------------
            1. AI Chatbot
            2. Translate Text
            3. Speech to Text
            4. Text to Speech
            5. Save Speech to WAV
            0. Back
            ==========================================
            """)

            choice = input("Select an option: ").strip()

            if choice == "1":
                self.chatbot()
            elif choice == "2":
                self.translate()
            elif choice == "3":
                self.speech_to_text()
            elif choice == "4":
                self.text_to_speech()
            elif choice == "5":
                self.save_speech()
            elif choice == "0":
                return
            else:
                print("Invalid option.")
