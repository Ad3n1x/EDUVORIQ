
import os
import time

import numpy as np
import sounddevice as sd
import whisper

from scipy.io.wavfile import write

_model = None

# Internal recording behaviour
SILENCE_SECONDS = 5
SPEECH_THRESHOLD = 0.015
MAX_WAIT_FOR_SPEECH = 15
MAX_RECORDING_SECONDS = 120

def record_audio(
    duration=None,
    output_file="recording.wav",
    sample_rate=16000
):
    """
    If duration is provided, record for that fixed duration.

    If duration is None, listen until speech is detected and
    automatically stop after five consecutive seconds of silence.
    """

    try:
        if duration is not None:
            if duration <= 0:
                return {
                    "status": False,
                    "message": "Recording duration must be positive."
                }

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

        print("Listening... Speak when ready.")
        print("Recording stops after 5 seconds of silence.")

        block_size = 1024
        block_duration = block_size / sample_rate

        recorded_audio = []
        silence_duration = 0
        speech_detected = False

        start_time = time.monotonic()

        with sd.InputStream(
            samplerate=sample_rate,
            channels=1,
            dtype="float32",
            blocksize=block_size
        ) as stream:

            while True:
                audio_block, overflowed = stream.read(block_size)

                if overflowed:
                    print("Warning: Audio input overflow detected.")

                current_time = time.monotonic()

                if current_time - start_time >= MAX_RECORDING_SECONDS:
                    break

                volume = float(np.sqrt(np.mean(audio_block ** 2)))

                if volume >= SPEECH_THRESHOLD:
                    speech_detected = True
                    silence_duration = 0
                    recorded_audio.append(audio_block.copy())

                elif speech_detected:
                    recorded_audio.append(audio_block.copy())
                    silence_duration += block_duration

                    if silence_duration >= SILENCE_SECONDS:
                        break

                elif current_time - start_time >= MAX_WAIT_FOR_SPEECH:
                    return {
                        "status": False,
                        "message": "No speech detected. Please try again."
                    }

        if not speech_detected or not recorded_audio:
            return {
                "status": False,
                "message": "No speech was detected."
            }

        audio_data = np.concatenate(recorded_audio, axis=0)

        audio_data = np.clip(
            audio_data * 32767,
            -32768,
            32767
        ).astype(np.int16)

        write(output_file, sample_rate, audio_data)

        return {
            "status": True,
            "message": "Recording completed",
            "file": output_file
        }

    except Exception as error:
        return {
            "status": False,
            "message": str(error)
        }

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

    except Exception as error:
        return {
            "status": False,
            "message": str(error)
        }
