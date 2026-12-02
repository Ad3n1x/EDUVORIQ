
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

    @staticmethod
    def ask_yes_no(prompt, default=False):
        default_text = "Y/n" if default else "y/N"
        answer = input(f"{prompt} ({default_text}): ").strip().lower()

        if not answer:
            return default

        return answer in ("y", "yes", "1")

    @staticmethod
    def get_speech_languages():
        return {
            "en": "English",
            "fr": "French",
            "es": "Spanish",
            "de": "German",
            "pt": "Portuguese",
            "it": "Italian",
            "nl": "Dutch",
            "ru": "Russian",
            "zh": "Chinese",
            "ja": "Japanese",
            "ko": "Korean",
            "ar": "Arabic",
            "hi": "Hindi",
            "yo": "Yoruba",
            "ha": "Hausa",
            "ig": "Igbo",
            "sw": "Swahili",
        }

    def choose_language(self, prompt, languages):
        if not isinstance(languages, dict) or not languages:
            print("No language options are currently available.")
            return None

        available = sorted(languages.items())

        print(f"\n{prompt}")

        for index, (code, name) in enumerate(available, start=1):
            print(f"{index}. {name} ({code})")

        print("0. Automatic detection")

        while True:
            choice = input("Select language: ").strip()

            if choice == "0":
                return None

            if choice.isdigit():
                index = int(choice) - 1

                if 0 <= index < len(available):
                    return available[index][0]

            for code, name in available:
                if choice.lower() == code.lower():
                    return code

                if choice.lower() == name.lower():
                    return code

            print("Invalid selection. Try again.")

    def choose_input_method(self):
        print("""
========== INPUT METHOD ==========
1. Type a message
2. Speak a message
""")

        choice = input("Select input method: ").strip()

        return "voice" if choice == "2" else "text"

    def choose_response_mode(self):
        print("""
========== RESPONSE FORMAT ==========
1. Display text only
2. Read aloud
3. Display text and read aloud
""")

        choice = input("Select response format: ").strip()

        return {
            "1": "text",
            "2": "voice",
            "3": "both"
        }.get(choice, "text")

    def capture_voice(self, language=None):
        print("\nRecording will begin. Speak clearly.")
        print("Recording will stop after 5 seconds of silence.")

        # Requires record_and_transcribe to support silence_timeout.
        result = self.ai.record_and_transcribe(
            duration=None,
            language=language,
            silence_timeout=5
        )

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

    def speak_response(self, text):
        result = self.ai.speak(text)

        if not isinstance(result, dict) or not result.get("status"):
            message = (
                result.get("message", "Speech playback failed")
                if isinstance(result, dict)
                else "Speech playback failed"
            )

            print("[AUDIO ERROR]", message)

    def chatbot(self):
        print("\n========== EDUVORIQ AI CHAT ==========")

        if not self.ai.is_enabled("chatbot"):
            print("Chatbot is disabled.")
            return

        input_method = self.choose_input_method()
        response_mode = self.choose_response_mode()

        language = None

        if input_method == "voice":
            language = self.choose_language(
                "SPEECH RECOGNITION LANGUAGE",
                self.get_speech_languages()
            )

        print("\nChatbot ready.")
        print("Type /exit to return.")

        while True:
            if input_method == "voice":
                message = self.capture_voice(language)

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

            if result.get("status"):
                answer = result["response"]

                if response_mode in ("text", "both"):
                    print(
                        f"\nEDUVORIQ AI "
                        f"({result.get('provider', 'AI')}):\n"
                        f"{answer}"
                    )

                if response_mode in ("voice", "both"):
                    self.speak_response(answer)

                self.history.extend([
                    {"role": "user", "content": message},
                    {"role": "assistant", "content": answer}
                ])

                self.history = self.history[-24:]

            else:
                print("[ERROR]", result.get("message"))

    def translate(self):
        print("\n========== TRANSLATION ==========")

        if not self.ai.is_enabled("translator"):
            print("Translator is disabled.")
            return

        languages = self.ai.supported_languages()

        if not isinstance(languages, dict) or not languages:
            print("No translation language packages are installed.")
            return

        if "error" in languages:
            print("Language retrieval failed:", languages["error"])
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

            print("\nTranslation:")
            print(translated)

            if translated and self.ask_yes_no(
                "Would you like to hear the translation?"
            ):
                self.speak_response(translated)

        else:
            print("[ERROR]", result.get("message"))

    def speech_to_text(self):
        print("\n========== SPEECH TO TEXT ==========")

        if not self.ai.is_enabled("speech_to_text"):
            print("Speech recognition is disabled.")
            return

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

        language = self.choose_language(
            "SPEECH RECOGNITION LANGUAGE",
            self.get_speech_languages()
        )

        print("\nRecording...")

        result = self.ai.record_and_transcribe(
            duration=duration,
            language=language
        )

        if isinstance(result, dict) and result.get("status"):
            transcription = result.get("text", "")

            print("\nTranscription:", transcription)

            if transcription and self.ask_yes_no(
                "Would you like to hear the transcription?"
            ):
                self.speak_response(transcription)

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
                print("\nAVAILABLE VOICES")

                for index, voice in enumerate(voices, start=1):
                    print(
                        f"{index}. {voice.get('name', 'Unknown voice')}"
                    )

                choice = input(
                    "\nChoose voice (Enter for default): "
                ).strip()

                if choice:
                    try:
                        index = int(choice) - 1

                        if 0 <= index < len(voices):
                            voice_id = voices[index]["id"]
                        else:
                            print("Invalid selection. Using default voice.")

                    except (ValueError, KeyError, IndexError):
                        print("Invalid selection. Using default voice.")
        else:
            print("Using the default installed voice.")

        result = self.ai.speak(text, voice_id=voice_id)

        if not result.get("status"):
            print("[ERROR]", result.get("message"))

    def save_speech(self):
        print("\n========== SAVE SPEECH ==========")

        if not self.ai.is_enabled("text_to_speech"):
            print("Text to speech is disabled.")
            return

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
