from config.ai_config import AI_SETTINGS
from database.ai_services import ai_services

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

    # Check whether an application feature is enabled
    def is_enabled(self, service: str) -> bool:

        if not AI_SETTINGS.get("enabled", False):
            return False

        if not AI_SETTINGS.get(service, False):
            return False

        return bool(self.school_settings.get(service, True))

    # Check provider availability from the database
    def provider_available(self, provider: str) -> bool:

        service_code = provider.strip().upper()

        if service_code not in ("GEMINI", "GROQ"):
            return False

        try:
            service = ai_services.get_service(service_code)

            if not service or not isinstance(service, dict):
                return False

            return bool(service.get("is_available", False))

        except Exception as error:
            print(f"Provider availability error: {error}")
            return False

    # Get all currently available providers
    def available_providers(self) -> list[str]:

        return [
            provider.lower()
            for provider in ("GEMINI", "GROQ")
            if self.provider_available(provider)
        ]

    # Chatbot with automatic provider fallback
    def chatbot(
        self,
        message: str,
        history=None,
        provider="auto",
        role=None,
        school_name=None
    ) -> dict:

        if not self.is_enabled("chatbot"):
            return {
                "status": False,
                "message": "Chatbot is disabled"
            }

        if not isinstance(message, str) or not message.strip():
            return {
                "status": False,
                "message": "Message cannot be empty"
            }

        if not isinstance(provider, str):
            return {
                "status": False,
                "message": "Invalid provider selection"
            }

        provider = provider.strip().lower()
        available = self.available_providers()

        if not available:
            return {
                "status": False,
                "message": "No AI provider is currently available"
            }

        # Automatic provider selection
        if provider == "auto":
            selected_providers = [
                item for item in ("groq", "gemini")
                if item in available
            ]

        # Explicit provider selection
        elif provider in ("groq", "gemini"):
            if provider not in available:
                return {
                    "status": False,
                    "message": (
                        f"{provider.title()} is currently unavailable"
                    )
                }

            selected_providers = [provider]

        else:
            return {
                "status": False,
                "message": "Unsupported AI provider"
            }

        errors = []

        for selected in selected_providers:
            try:
                result = chatbot_response(
                    message,
                    history=history,
                    provider=selected,
                    role=role,
                    school_name=school_name
                )

                if isinstance(result, dict) and result.get("status"):
                    return result

                error_message = (
                    result.get("message", "Provider request failed")
                    if isinstance(result, dict)
                    else "Invalid provider response"
                )

                errors.append({
                    "provider": selected,
                    "error": error_message
                })

            except Exception as error:
                errors.append({
                    "provider": selected,
                    "error": str(error)
                })

        return {
            "status": False,
            "message": "All available AI providers failed",
            "errors": errors
        }

    # Translation
    def translate(self, text, source_language, target_language):

        if not self.is_enabled("translator"):
            return {
                "status": False,
                "message": "Translator is disabled"
            }

        return translate_text(
            text,
            source_language,
            target_language
        )

    def supported_languages(self):

        if not self.is_enabled("translator"):
            return {
                "status": False,
                "message": "Translator is disabled"
            }

        return get_supported_languages()

    # Speech recognition
    # duration=None activates the speech module's internal
    # voice-activity and five-second silence detection.
    # Pass a positive duration for fixed-length recording.
    def record(self, duration=None, output_file="recording.wav"):

        if not self.is_enabled("speech_to_text"):
            return {
                "status": False,
                "message": "Speech recognition is disabled"
            }

        return record_audio(
            duration=duration,
            output_file=output_file
        )

    def transcribe(self, audio_file, language=None):

        if not self.is_enabled("speech_to_text"):
            return {
                "status": False,
                "message": "Speech recognition is disabled"
            }

        return transcribe_audio(
            audio_file,
            language=language
        )

    def record_and_transcribe(self, duration=None, language=None):

        recording = self.record(duration=duration)

        if not isinstance(recording, dict) or not recording.get("status"):
            return recording if isinstance(recording, dict) else {
                "status": False,
                "message": "Recording failed"
            }

        audio_file = recording.get("file")

        if not audio_file:
            return {
                "status": False,
                "message": "Recording file was not returned"
            }

        return self.transcribe(
            audio_file,
            language=language
        )

    # Text-to-speech
    def speak(self, text, rate=170, volume=1.0, voice_id=None):

        if not self.is_enabled("text_to_speech"):
            return {
                "status": False,
                "message": "Text to speech is disabled"
            }

        return speak_text(
            text,
            rate=rate,
            volume=volume,
            voice_id=voice_id
        )

    def save_speech(
        self,
        text,
        output_file="speech.wav",
        rate=170,
        volume=1.0,
        voice_id=None
    ):

        if not self.is_enabled("text_to_speech"):
            return {
                "status": False,
                "message": "Text to speech is disabled"
            }

        return save_speech(
            text,
            output_file=output_file,
            rate=rate,
            volume=volume,
            voice_id=voice_id
        )

    def voices(self):

        if not self.is_enabled("text_to_speech"):
            return {
                "status": False,
                "message": "Text to speech is disabled"
            }

        return get_voices()


ai = AIManager()
