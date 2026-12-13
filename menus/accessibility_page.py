import re
import unicodedata

import pyttsx3


class accessibility_page:
    NUMBER_WORDS = {
        "en": {
            "zero": 0,
            "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
            "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
            "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
            "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
            "nineteen": 19, "twenty": 20, "twenty one": 21,
            "twenty two": 22, "twenty three": 23, "twenty four": 24,
            "twenty five": 25, "twenty six": 26, "twenty seven": 27,
            "twenty eight": 28, "twenty nine": 29, "thirty": 30
        },
        "fr": {
            "zero": 0,
            "un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4,
            "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9,
            "dix": 10, "onze": 11, "douze": 12, "treize": 13,
            "quatorze": 14, "quinze": 15, "seize": 16, "dix sept": 17,
            "dix huit": 18, "dix neuf": 19, "vingt": 20,
            "vingt et un": 21, "vingt deux": 22, "vingt trois": 23,
            "vingt quatre": 24, "vingt cinq": 25, "vingt six": 26,
            "vingt sept": 27, "vingt huit": 28, "vingt neuf": 29,
            "trente": 30
        },
        "es": {
            "cero": 0,
            "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4,
            "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
            "diez": 10, "once": 11, "doce": 12, "trece": 13,
            "catorce": 14, "quince": 15, "dieciseis": 16,
            "diecisiete": 17, "dieciocho": 18, "diecinueve": 19,
            "veinte": 20, "veintiuno": 21, "veintidos": 22,
            "veintitres": 23, "veinticuatro": 24, "veinticinco": 25,
            "veintiseis": 26, "veintisiete": 27, "veintiocho": 28,
            "veintinueve": 29, "treinta": 30
        },
        "de": {
            "null": 0,
            "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "funf": 5,
            "sechs": 6, "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,
            "elf": 11, "zwolf": 12, "dreizehn": 13, "vierzehn": 14,
            "funfzehn": 15, "sechzehn": 16, "siebzehn": 17,
            "achtzehn": 18, "neunzehn": 19, "zwanzig": 20,
            "einundzwanzig": 21, "zweiundzwanzig": 22,
            "dreiundzwanzig": 23, "vierundzwanzig": 24,
            "funfundzwanzig": 25, "sechsundzwanzig": 26,
            "siebenundzwanzig": 27, "achtundzwanzig": 28,
            "neunundzwanzig": 29, "dreissig": 30
        },
        "it": {
            "zero": 0,
            "uno": 1, "una": 1, "due": 2, "tre": 3, "quattro": 4,
            "cinque": 5, "sei": 6, "sette": 7, "otto": 8, "nove": 9,
            "dieci": 10, "undici": 11, "dodici": 12, "tredici": 13,
            "quattordici": 14, "quindici": 15, "sedici": 16,
            "diciassette": 17, "diciotto": 18, "diciannove": 19,
            "venti": 20, "ventuno": 21, "ventidue": 22, "ventitre": 23,
            "ventiquattro": 24, "venticinque": 25, "ventisei": 26,
            "ventisette": 27, "ventotto": 28, "ventinove": 29,
            "trenta": 30
        },
        "ha": {
            "sifili": 0,
            "daya": 1, "ɗaya": 1, "biyu": 2, "uku": 3, "hudu": 4, "huɗu": 4, "biyar": 5,
            "shida": 6, "bakwai": 7, "takwas": 8, "tara": 9, "goma": 10,
            "goma sha daya": 11, "goma sha biyu": 12,
            "goma sha uku": 13, "goma sha hudu": 14,
            "goma sha biyar": 15, "goma sha shida": 16,
            "goma sha bakwai": 17, "goma sha takwas": 18,
            "goma sha tara": 19, "ashirin": 20,
            "ashirin da daya": 21, "ashirin da ɗaya": 21, "ashirin da biyu": 22,
            "ashirin da uku": 23, "ashirin da hudu": 24,
            "ashirin da biyar": 25, "ashirin da shida": 26,
            "ashirin da bakwai": 27, "ashirin da takwas": 28,
            "ashirin da tara": 29, "talatin": 30
        },
        "yo": {
            "odo": 0,
            "okan": 1, "eji": 2, "eta": 3, "erin": 4, "arun": 5,
            "efa": 6, "eje": 7, "ejo": 8, "esan": 9, "ewa": 10,
            "mokanla": 11, "mejila": 12, "metala": 13, "merinla": 14,
            "medogun": 15, "merindinlogun": 16, "metadinlogun": 17,
            "mejidinlogun": 18, "mokandinlogun": 19, "ogun": 20,
            "mokanlelogun": 21, "mejilelogun": 22, "metalelogun": 23,
            "merinlelogun": 24, "medogbon": 25, "merindinlogbon": 26,
            "metadinlogbon": 27, "mejidinlogbon": 28,
            "mokandinlogbon": 29, "ogbon": 30
        },
        "ar": {
            "صفر": 0,
            "واحد": 1, "واحدة": 1, "اثنان": 2, "اثنين": 2,
            "ثلاثة": 3, "اربعة": 4, "خمسة": 5, "ستة": 6,
            "سبعة": 7, "ثمانية": 8, "تسعة": 9, "عشرة": 10,
            "احد عشر": 11, "اثنا عشر": 12, "اثني عشر": 12,
            "ثلاثة عشر": 13, "اربعة عشر": 14, "خمسة عشر": 15,
            "ستة عشر": 16, "سبعة عشر": 17, "ثمانية عشر": 18,
            "تسعة عشر": 19, "عشرون": 20, "واحد وعشرون": 21,
            "اثنان وعشرون": 22, "ثلاثة وعشرون": 23,
            "اربعة وعشرون": 24, "خمسة وعشرون": 25,
            "ستة وعشرون": 26, "سبعة وعشرون": 27,
            "ثمانية وعشرون": 28, "تسعة وعشرون": 29, "ثلاثون": 30
        }
    }

    @staticmethod
    def normalize_text(text):
        text = unicodedata.normalize("NFKD", str(text).casefold())
        text = "".join(
            character for character in text
            if not unicodedata.combining(character)
        )
        text = re.sub(r"[^\w\s]", " ", text)
        return " ".join(text.split())

    def localized_message(self, text):
        """Return an accessibility message in the selected interface language."""
        translator = getattr(self, "translator", None)
        language = getattr(self, "language", "en")
        if translator and language != "en":
            response = translator.translate(text, language)
            if response["status"]:
                return response["trans_text"]
        return text

    def accessibility(self, text):
        from modules.accessibility import translate

        if not getattr(self, "accessibility_setup", False):
            self.translator = translate()

            self.language = input(
                """Choose translation language (Argos Translate)
                (en for english,
                ar for arabic,
                es for spanish,
                it for italian,
                de for german,
                fr for french).
                Yoruba and Hausa are available for voice input only,
                not text translation: """
            ).strip().casefold() or "en"

            if self.language in ("yo", "ha"):
                print(self.localized_message(
                    "Yoruba and Hausa voice input can be attempted with Whisper, "
                    "but Argos Translate does not provide text translation for them. "
                    "Using English for translated text."
                ))
                self.language = "en"

            response = self.translator.translate(
                "Do you want it to be read aloud (yes/no): ",
                self.language
            )
            tts_prompt = (
                response["trans_text"] if response["status"]
                else "Do you want it to be read aloud (yes/no): "
            )
            print(tts_prompt, end="")
            self.tts = input().strip().casefold()

            response = self.translator.translate(
                "Do you want to use voice input (yes/no): ",
                self.language
            )
            voice_prompt = (
                response["trans_text"] if response["status"]
                else "Do you want to use voice input (yes/no): "
            )
            print(voice_prompt, end="")
            self.voice_input = input().strip().casefold()

            if self.voice_input in ("yes", "y"):
                print(self.localized_message(
                    "Voice input uses Whisper language detection. "
                    "You can try Yoruba or Hausa; recognition accuracy may vary."
                ))

            self.accessibility_setup = True

        response = self.translator.translate(text, self.language)
        message = text
        if response["status"]:
            message = response["trans_text"]
        else:
            print(self.localized_message(
                f"Translation unavailable for '{self.language}'. "
                "Showing the original text instead."
            ))
        print(message)

        if self.tts in ("yes", "y"):
            pyttsx3.speak(message)

    def get_accessible_input(self):
        """Read a text field from speech when voice input is enabled."""
        if getattr(self, "voice_input", "no") not in ("yes", "y"):
            return input().strip()

        from modules.accessibility import speech_to_text

        if getattr(self, "stt", None) is None:
            self.stt = speech_to_text(self.accessibility)

        try:
            spoken_text, _detected_language = self.stt.speech_to_text()
            if isinstance(spoken_text, (list, tuple)):
                spoken_text = " ".join(str(part) for part in spoken_text)
            value = str(spoken_text).strip()
            if not value:
                print(self.localized_message("No speech was recognized."))
                return input(self.localized_message("Please type your response: ")).strip()
            print(f"{self.localized_message('You said:')} {value}")
            return value
        except Exception as error:
            print(self.localized_message(f"Voice input failed: {error}"))
            return input(self.localized_message("Please type your response: ")).strip()

    def _get_menu_option_value(self):
        if getattr(self, "voice_input", "no") not in ("yes", "y"):
            return input().strip()

        from modules.accessibility import speech_to_text

        if getattr(self, "stt", None) is None:
            self.stt = speech_to_text(self.accessibility)

        try:
            spoken_text, detected_language = self.stt.speech_to_text()

            if isinstance(spoken_text, (list, tuple)):
                spoken_text = " ".join(str(part) for part in spoken_text)

            option = self.normalize_text(spoken_text)
            print(f"{self.localized_message('You said:')} {spoken_text}")

            for prefix in ("option ", "number ", "numero ", "numéro "):
                if option.startswith(prefix):
                    option = option[len(prefix):].strip()

            if option.isdigit():
                return option

            # Try the detected language first, then the chosen interface
            # language, then the remaining dictionaries for mixed-language speech.
            languages = [
                detected_language,
                getattr(self, "language", "en")
            ]
            languages.extend(self.NUMBER_WORDS.keys())

            for language in languages:
                if language in self.NUMBER_WORDS:
                    words = self.NUMBER_WORDS[language]
                    if option in words:
                        return str(words[option])

            return option

        except Exception as error:
            print(self.localized_message(f"Voice input failed: {error}"))
            return input(self.localized_message("Please enter your option using the keyboard: ")).strip()

    def get_menu_option(self):
        """Read a menu choice, with a global EDUVORIQ AI assistant shortcut."""
        while True:
            option = self._get_menu_option_value()
            if str(option).strip().casefold() not in ("ai", "/ai", "assistant", "chatbot"):
                return option

            from menus.ai_assistant_page import ai_assistant_page

            assistant = self.share_accessibility(ai_assistant_page())
            self.accessibility(
                "Opening EDUVORIQ AI Assistant. Type 0 in the chat to return "
                "to this menu."
            )
            assistant.chat()
            self.accessibility("Enter your menu option: ")

    def share_accessibility(self, page):
        for name in ("translator", "language", "tts", "voice_input", "accessibility_setup", "stt"):
            if hasattr(self, name):
                setattr(page, name, getattr(self, name))
        return page
