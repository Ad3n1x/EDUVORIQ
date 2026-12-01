import sounddevice as sd
from scipy.io.wavfile import write
import whisper
import os

_model = None

def record_audio(duration=5, output_file="recording.wav", sample_rate=16000):
    try:
        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()
        write(output_file, sample_rate, audio)

        return {
            "status": True,
            "message": "Recording completed",
            "file": output_file
        }

    except Exception as e:
        return {"status": False, "message": str(e)}

def load_model(model_size="tiny"):
    global _model

    if _model is None:
        _model = whisper.load_model(model_size)

    return _model

def transcribe_audio(audio_file, language=None, model_size="tiny"):
    try:
        if not os.path.isfile(audio_file):
            return {
                "status": False,
                "message": "Audio file not found"
            }

        model = load_model(model_size)

        result = model.transcribe(
            audio_file,
            language=language,
            fp16=False
        )

        return {
            "status": True,
            "message": "Transcription successful",
            "text": result["text"].strip(),
            "language": result["language"]
        }

    except Exception as e:
        return {"status": False, "message": str(e)}