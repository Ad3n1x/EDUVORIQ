import argostranslate.translate as tr
import whisper
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write


class translate:
    def translate(self, text, second_language):
        try:
            translate_text = tr.translate(text, "en", second_language)
            return {
                "status": True,
                "trans_text": translate_text
            }
        except Exception as e:
            return {
                "status": False,
                "message": str(e)
            }


class speech_to_text:
    SAMPLE_RATE = 16000
    AUDIO_FILE = "speech.wav"
    VOICE_FILE = "voice.mp3"

    SILENCE_DURATION = 5
    MAX_DURATION = 60
    START_TIMEOUT = 10
    CHUNK_DURATION = 0.25
    SILENCE_THRESHOLD = 500

    Languages = {
        "1": {
            "name": "French",
            "code": "fr",
            "voice": "fr-FR-DeniseNeural"
        },
        "2": {
            "name": "Spanish",
            "code": "es",
            "voice": "es-ES-ElviraNeural"
        },
        "3": {
            "name": "German",
            "code": "de",
            "voice": "de-DE-KatjaNeural"
        },
        "4": {
            "name": "Italian",
            "code": "it",
            "voice": "it-IT-ElsaNeural"
        },
        "5": {
            "name": "Yoruba",
            "code": "yo",
            "voice": "yo-NG-AminaNeural"
        },
        "6": {
            "name": "Arabic",
            "code": "ar",
            "voice": "ar-SA-HamedNeural"
        },
        "7": {
            "name": "Hausa",
            "code": "ha",
            "voice": "ha-Latn-NG-AminuNeural"
        }
    }

    def __init__(self, message_handler=None):
        self.message_handler = message_handler
        self._message("Loading Whisper model...")
        self.model = whisper.load_model("base")
        self._message("Whisper loaded successfully")

    def _message(self, message):
        if self.message_handler:
            self.message_handler(message)
        else:
            print(message)

    def record_audio(self):
        self._message("Speak now...")

        audio_chunks = []
        silence_time = 0
        elapsed_time = 0
        speech_started = False

        chunk_size = int(
            self.SAMPLE_RATE * self.CHUNK_DURATION
        )

        with sd.InputStream(
            samplerate=self.SAMPLE_RATE,
            channels=1,
            dtype="int16"
        ) as stream:

            while elapsed_time < self.MAX_DURATION:
                audio, _ = stream.read(chunk_size)
                audio_chunks.append(audio.copy())

                volume = np.sqrt(
                    np.mean(audio.astype(np.float32) ** 2)
                )

                elapsed_time += self.CHUNK_DURATION

                if volume > self.SILENCE_THRESHOLD:
                    speech_started = True
                    silence_time = 0
                elif speech_started:
                    silence_time += self.CHUNK_DURATION

                    if silence_time >= self.SILENCE_DURATION:
                        self._message("Recording stopped.")
                        break

                elif elapsed_time >= self.START_TIMEOUT:
                    raise TimeoutError("No speech detected.")

        if not speech_started:
            raise TimeoutError("No speech detected.")

        audio_data = np.concatenate(audio_chunks, axis=0)

        write(
            self.AUDIO_FILE,
            self.SAMPLE_RATE,
            audio_data
        )

    def speech_to_text(self):
        self.record_audio()

        result = self.model.transcribe(self.AUDIO_FILE)

        text = result["text"]
        language = result["language"]

        return text, language
