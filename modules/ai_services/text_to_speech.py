import pyttsx3

def get_voices():
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")

        return {
            "status": True,
            "voices": [
                {
                    "id": voice.id,
                    "name": voice.name
                }
                for voice in voices
            ]
        }

    except Exception as e:
        return {"status": False, "message": str(e)}

def speak_text(text, rate=170, volume=1.0, voice_id=None):
    try:
        if not text or not text.strip():
            return {"status": False, "message": "Text cannot be empty"}

        engine = pyttsx3.init()
        engine.setProperty("rate", rate)
        engine.setProperty("volume", max(0.0, min(1.0, volume)))

        if voice_id:
            engine.setProperty("voice", voice_id)

        engine.say(text)
        engine.runAndWait()
        engine.stop()

        return {"status": True, "message": "Speech completed"}

    except Exception as e:
        return {"status": False, "message": str(e)}

def save_speech(text, output_file="speech.wav", rate=170, volume=1.0, voice_id=None):
    try:
        if not text or not text.strip():
            return {"status": False, "message": "Text cannot be empty"}

        engine = pyttsx3.init()
        engine.setProperty("rate", rate)
        engine.setProperty("volume", max(0.0, min(1.0, volume)))

        if voice_id:
            engine.setProperty("voice", voice_id)

        engine.save_to_file(text, output_file)
        engine.runAndWait()
        engine.stop()

        return {
            "status": True,
            "message": "Audio saved successfully",
            "file": output_file
        }

    except Exception as e:
        return {"status": False, "message": str(e)}