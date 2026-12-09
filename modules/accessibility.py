import argostranslate
import argostranslate.translate as tr
import whisper
class translate():
    def translate(self,text,second_language):
        try:
            translate_text = tr.translate(text,"en",second_language)
            return{
                "status":True,
                "trans_text" : translate_text
            }
        except Exception as e:
            return{
                "status": False,
                "message": str(e)
            }


    SAMPLE_RATE = 16000
    DURATION = 10
    AUDIO_FILE = "speech.wav"
    VOICE_FILE = "voice.mp3"


    print("Loading Whisper model")

    model = whisper.load_model("base")
    # print(whisper.available_models())
    print("Whisper loaded successfully")

    Languages = {
        "1" : {
            "name": "French",
            "code": "fr",
            "voice": "fr-FR-DeniseNeural"
        },
        "2" : {
            "name": "Spanish",
            "code": "es",
            "voice": "es-ES-ElviraNeural"},
        "3" : {
            "name": "German",
            "code": "de",
            "voice": "de-DE-KatjaNeural"
        },
        "4" : {
            "name": "Italian",
            "code": "it",
            "voice": "it-IT-ElsaNeural"},
        "5" : {
            "name": "Yoruba",
            "code": "yo",
            "voice": "yo-NG-AminaNeural"},
        "6" : {
            "name": "Arabic",
            "code": "ar",
            "voice": "ar-SA-HamedNeural"},
        "7" : {
            "name": "Hausa",
            "code": "ha",
            "voice": "ha-Latn-NG-AminuNeural"},
    }

    def record_audio(self):
        print("speak now\n")
        data =sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        write(AUDIO_FILE,
              SAMPLE_RATE,
              data)
    self.record_audio()

    def speech_to_text():
        result = model.transcribe(AUDIO_FILE)
        text = result["text"]
        language = result["language"]

        return text, language
    record_audio()
    text, language = speech_to_text()
    print("you said ", text)
    print("Language: ", language)
