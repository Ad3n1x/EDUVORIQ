from config.ai_config import AI_SETTINGS
from modules.ai_services.chatbot import chatbot_response

from modules.ai_services.translator import (
    translate_text,
    get_supported_languages
)

from modules.ai_services.speech_to_text import (
    record_audio,
    transcribe_audio
)

from modules.ai_services.text_to_speech import (
    speak_text,
    save_speech,
    get_voices
)


class AIManager:

    def __init__(self, school_settings=None):
        self.school_settings = school_settings or {}

    def is_enabled(self, service):
        if not AI_SETTINGS.get("enabled", False):
            return False

        if not AI_SETTINGS.get(service, False):
            return False

        return self.school_settings.get(service, True)

    def translate(self, text, source_language, target_language):
        if not self.is_enabled("translator"):
            return {"status": False, "message": "Translator is disabled"}

        return translate_text(text, source_language, target_language)

    def supported_languages(self):
        if not self.is_enabled("translator"):
            return {"error": "Translator is disabled"}

        return get_supported_languages()

    def record(self, duration=5, output_file="recording.wav"):
        if not self.is_enabled("speech_to_text"):
            return {"status": False, "message": "Speech recognition is disabled"}

        return record_audio(duration=duration, output_file=output_file)

    def transcribe(self, audio_file, language=None):
        if not self.is_enabled("speech_to_text"):
            return {"status": False, "message": "Speech recognition is disabled"}

        return transcribe_audio(audio_file, language=language)

    def record_and_transcribe(self, duration=5, language=None):
        recording = self.record(duration=duration)

        if not recording["status"]:
            return recording

        return self.transcribe(recording["file"], language=language)

    def speak(self, text, rate=170, volume=1.0, voice_id=None):
        if not self.is_enabled("text_to_speech"):
            return {"status": False, "message": "Text to speech is disabled"}

        return speak_text(text, rate=rate, volume=volume, voice_id=voice_id)

    def save_speech(self, text, output_file="speech.wav",
                    rate=170, volume=1.0, voice_id=None):
        if not self.is_enabled("text_to_speech"):
            return {"status": False, "message": "Text to speech is disabled"}

        return save_speech(
            text,
            output_file=output_file,
            rate=rate,
            volume=volume,
            voice_id=voice_id
        )

    def voices(self):
        if not self.is_enabled("text_to_speech"):
            return {"status": False, "message": "Text to speech is disabled"}

        return get_voices()

    def chatbot(
        self,
        message,
        history=None,
        provider="auto",
        role=None,
        school_name=None
    ):
        if not self.is_enabled("chatbot"):
            return {
                "status": False,
                "message": "Chatbot is disabled"
            }

        return chatbot_response(
            message,
            history=history,
            provider=provider,
            role=role,
            school_name=school_name
        )

ai = AIManager()
