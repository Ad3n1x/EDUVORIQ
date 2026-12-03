
from modules.ai_services.manager import AIManager

class ai_page:

    SPEECH_LANGUAGES = {
        "ar": "Arabic",
        "bn": "Bengali",
        "de": "German",
        "en": "English",
        "es": "Spanish",
        "fa": "Persian",
        "fr": "French",
        "ha": "Hausa",
        "hi": "Hindi",
        "ig": "Igbo",
        "it": "Italian",
        "ja": "Japanese",
        "ko": "Korean",
        "nl": "Dutch",
        "pt": "Portuguese",
        "ru": "Russian",
        "sw": "Swahili",
        "tr": "Turkish",
        "ur": "Urdu",
        "yo": "Yoruba",
        "zh": "Chinese"
    }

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

    @staticmethod
    def ask_yes_no(prompt, default=False):
        suffix = "Y/n" if default else "y/N"
        answer = input(f"{prompt} ({suffix}): ").strip().lower()

        if not answer:
            return default

        return answer in ("y", "yes")

    @staticmethod
    def choose_input_method():
        print("\nInput method")
        print("1. Type")
        print("2. Speak")

        choice = input("Choose input method: ").strip()
        return "voice" if choice == "2" else "text"

    @staticmethod
    def choose_response_mode():
        print("\nResponse output")
        print("1. Display text")
        print("2. Read aloud")
        print("3. Display text and read aloud")

        choice = input("Choose output mode: ").strip()
        return {
            "2": "voice",
            "3": "both"
        }.get(choice, "text")

    def choose_language(self):
        print("\nSpeech recognition language")
        print("0. Automatic detection")

        for code, name in sorted(self.SPEECH_LANGUAGES.items()):
            print(f"{code}. {name}")

        choice = input("Language code (default automatic): ").strip().lower()

        if not choice or choice == "0":
            return None

        if choice not in self.SPEECH_LANGUAGES:
            print("Unknown language code. Automatic detection will be used.")
            return None

        return choice

    def capture_voice(self, language=None):
        result = self.ai.record_and_transcribe(language=language)

        if not isinstance(result, dict) or not result.get("status"):
            message = (
                result.get("message", "Voice recording failed")
                if isinstance(result, dict)
                else "Voice recording failed"
            )
            print("[VOICE ERROR]", message)
            return None

        message = result.get("text", "").strip()

        if message:
            print("\nRecognised speech:", message)
        else:
            print("No speech was recognised.")

        return message or None

    def chatbot(self):
        print("\n========== EDUVORIQ AI CHAT ==========")
        print("This session's input and output choices reset when you leave.")
        print("Type /exit to return.")

        input_method = self.choose_input_method()
        output_mode = self.choose_response_mode()
        language = self.choose_language() if input_method == "voice" else None

        while True:
            if input_method == "voice":
                message = self.capture_voice(language=language)

                if message is None:
                    continue
            else:
                message = input("\nYou: ").strip()

            if message.lower() in {"/exit", "exit", "0"}:
                print("Leaving chatbot...")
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

            if not isinstance(result, dict):
                print("[ERROR] Invalid chatbot response.")
                continue

            if result.get("status"):
                answer = result.get("response", "")
                provider = result.get("provider", "AI")

                if output_mode in ("text", "both"):
                    print(f"\nEDUVORIQ AI ({provider}):\n{answer}")

                if output_mode in ("voice", "both"):
                    speech_result = self.ai.speak(answer)

                    if not speech_result.get("status"):
                        print("[VOICE ERROR]", speech_result.get("message"))

                self.history.extend([
                    {"role": "user", "content": message},
                    {"role": "assistant", "content": answer}
                ])

                self.history = self.history[-24:]

            else:
                print("[ERROR]", result.get("message", "Chatbot request failed."))

    def translate(self):
        print("\n========== TRANSLATION ==========")

        if not self.ai.is_enabled("translator"):
            print("Translator is disabled.")
            return

        languages = self.ai.supported_languages()

        if not isinstance(languages, dict):
            print("Language retrieval failed: invalid response from translator.")
            return

        if languages.get("status") is False:
            print("Language retrieval failed:", languages.get("message", "Unknown error"))
            return

        if not languages:
            print("No translation languages are available.")
            return

        for code, name in sorted(languages.items()):
            print(f"{code}: {name}")

        source = input("\nSource language code: ").strip()
        target = input("Target language code: ").strip()
        text = input("Text to translate: ").strip()

        if not text:
            print("Text cannot be empty.")
            return

        result = self.ai.translate(text, source, target)

        if result.get("status"):
            translated = result.get("translated_text", "")
            print("\nTranslation:", translated)

            if self.ask_yes_no("Read the translation aloud?"):
                speech_result = self.ai.speak(translated)

                if not speech_result.get("status"):
                    print("[VOICE ERROR]", speech_result.get("message"))
        else:
            print("[ERROR]", result.get("message"))

    def speech_to_text(self):
        print("\n========== SPEECH TO TEXT ==========")
        print("1. Automatic recording (stops after five seconds of silence)")
        print("2. Fixed recording duration")

        mode = input("Choose recording mode: ").strip()
        duration = None

        if mode == "2":
            try:
                duration = int(
                    input("Recording duration in seconds (1-120): ").strip()
                )

                if duration < 1 or duration > 120:
                    print("Duration must be between 1 and 120 seconds.")
                    return

            except ValueError:
                print("Invalid duration.")
                return
        elif mode not in ("", "1"):
            print("Invalid recording mode.")
            return

        language = self.choose_language()
        print("\nRecording...")

        result = self.ai.record_and_transcribe(
            duration=duration,
            language=language
        )

        if result.get("status"):
            transcription = result.get("text", "")
            print("\nTranscription:", transcription)

            if self.ask_yes_no("Read the transcription aloud?"):
                speech_result = self.ai.speak(transcription)

                if not speech_result.get("status"):
                    print("[VOICE ERROR]", speech_result.get("message"))
        else:
            message = (
                result.get("message", "Speech recognition failed")
                if isinstance(result, dict)
                else "Speech recognition failed"
            )
            print("[ERROR]", message)

    def text_to_speech(self):
        print("\n========== TEXT TO SPEECH ==========")

        if not self.ai.is_enabled("text_to_speech"):
            print("Text to speech is disabled.")
            return

        text = input("Enter text: ").strip()

        if not text:
            print("Text cannot be empty.")
            return

        voices_result = self.ai.voices()
        voice_id = None

        if isinstance(voices_result, dict) and voices_result.get("status"):
            voices = voices_result.get("voices", [])

            if voices:
                print("\nAvailable system voices:")

                for index, voice in enumerate(voices, start=1):
                    print(f"{index}. {voice.get('name', 'Unnamed voice')}")

                choice = input(
                    "Choose voice number (Enter for system default): "
                ).strip()

                if choice:
                    try:
                        selected = int(choice) - 1

                        if 0 <= selected < len(voices):
                            voice_id = voices[selected].get("id")
                        else:
                            print("Invalid selection. Using system default.")
                    except ValueError:
                        print("Invalid selection. Using system default.")

        result = self.ai.speak(text, voice_id=voice_id)

        if not result.get("status"):
            print("[ERROR]", result.get("message"))

    def save_speech(self):
        print("\n========== SAVE SPEECH ==========")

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
