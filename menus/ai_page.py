from modules.ai_services.manager import AIManager


class ai_page:
    """Interactive CLI for Eduvoriq's existing AI services."""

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
            role = role.get("role_code") or role.get("role_name") or role.get("name")
        value = str(role or "").strip().lower()
        return value.replace(" ", "_").replace("-", "_")

    @staticmethod
    def _show_result(result, value_key=None):
        if not isinstance(result, dict):
            print(result)
            return
        if result.get("status"):
            print("\n[SUCCESS]", result.get("message", "Completed"))
            if value_key and result.get(value_key) is not None:
                print(result[value_key])
            if result.get("provider"):
                print("Provider:", result["provider"])
        else:
            print("\n[ERROR]", result.get("message", "The service could not complete the request"))
            for error in result.get("errors", []):
                print(f"- {error.get('provider', 'Provider')}: {error.get('error', 'Unknown error')}")

    def chatbot(self):
        print("\n========== EDUVORIQ AI CHAT ==========")
        print("Type /exit to return to AI services.")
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
                print(f"\nEDUVORIQ AI ({result.get('provider', 'AI')}):\n{answer}")
                self.history.extend([
                    {"role": "user", "content": message},
                    {"role": "assistant", "content": answer}
                ])
                self.history = self.history[-24:]
            else:
                self._show_result(result)

    def translate(self):
        languages = self.ai.supported_languages()
        if not isinstance(languages, dict) or not languages:
            print("\n[INFO] No Argos Translate language packages are installed.")
            print("Install the required Argos language packages to enable offline translation.")
            if isinstance(languages, dict) and languages.get("error"):
                print(languages["error"])
            return

        print("\n========== TRANSLATION ==========")
        for code, name in sorted(languages.items()):
            print(f"{code}: {name}")
        source = input("\nSource language code: ").strip().lower()
        target = input("Target language code: ").strip().lower()
        text = input("Text to translate: ").strip()
        self._show_result(
            self.ai.translate(text, source, target),
            "translated_text"
        )

    def speech_to_text(self):
        try:
            duration = float(input("Recording duration in seconds (default 5): ").strip() or "5")
            if duration <= 0 or duration > 120:
                print("[ERROR] Duration must be between 1 and 120 seconds.")
                return
        except ValueError:
            print("[ERROR] Enter a valid number.")
            return

        language = input("Language code (leave blank for automatic detection): ").strip() or None
        print("\nRecording... speak clearly.")
        result = self.ai.record_and_transcribe(duration=duration, language=language)
        self._show_result(result, "text")

    def text_to_speech(self):
        print("\n========== TEXT TO SPEECH ==========")
        text = input("Enter text to read aloud: ").strip()
        if not text:
            print("[ERROR] Text cannot be empty.")
            return
        self._show_result(self.ai.speak(text))

    def save_speech(self):
        print("\n========== SAVE SPEECH ==========")
        text = input("Enter text to convert: ").strip()
        if not text:
            print("[ERROR] Text cannot be empty.")
            return
        output_file = input("Output WAV filename (default speech.wav): ").strip() or "speech.wav"
        self._show_result(self.ai.save_speech(text, output_file=output_file), "file")

    def menu(self):
        while True:
            print(f"""
========== EDUVORIQ AI SERVICES ==========
School: {self.school_name}
Role:   {self.role or 'general'}
------------------------------------------
1. AI Chatbot
2. Translate Text
3. Speech to Text
4. Text to Speech
5. Save Speech to WAV
0. Back
==========================================
""")
            choice = input("Select an AI service: ").strip()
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
                print("[ERROR] Invalid option.")
