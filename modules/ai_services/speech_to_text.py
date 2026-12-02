import os
import time

import numpy as np
import sounddevice as sd
import whisper
from scipy.io.wavfile import write


_model = None

# Internal recording safeguards. These are not caller options.
SILENCE_SECONDS = 5.0
MAX_WAIT_FOR_SPEECH = 15.0
MAX_RECORDING_SECONDS = 120.0
NOISE_CALIBRATION_SECONDS = 0.5
MIN_SPEECH_THRESHOLD = 0.012
NOISE_MULTIPLIER = 3.0
PRE_ROLL_SECONDS = 0.3


def record_audio(duration=None, output_file="recording.wav", sample_rate=16000):
    """
    Record audio.

    duration=None:
        Wait for speech and stop after five consecutive seconds of silence.

    duration=<positive number>:
        Record for the specified fixed duration.
    """
    try:
        if not isinstance(sample_rate, int) or sample_rate <= 0:
            return {"status": False, "message": "Invalid sample rate."}

        if duration is not None:
            if not isinstance(duration, (int, float)) or duration <= 0:
                return {
                    "status": False,
                    "message": "Recording duration must be positive."
                }

            if duration > MAX_RECORDING_SECONDS:
                return {
                    "status": False,
                    "message": f"Recording cannot exceed {int(MAX_RECORDING_SECONDS)} seconds."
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

        block_size = 1024
        block_duration = block_size / sample_rate
        calibration_blocks = max(
            1,
            int(NOISE_CALIBRATION_SECONDS / block_duration)
        )
        pre_roll_blocks = max(
            1,
            int(PRE_ROLL_SECONDS / block_duration)
        )

        print("Listening... remain quiet briefly, then speak.")
        print("Recording will stop after five seconds of silence.")

        noise_levels = []
        pre_roll = []
        recorded_audio = []
        speech_detected = False
        silence_duration = 0.0
        start_time = time.monotonic()
        threshold = MIN_SPEECH_THRESHOLD

        with sd.InputStream(
            samplerate=sample_rate,
            channels=1,
            dtype="float32",
            blocksize=block_size
        ) as stream:

            # Briefly estimate the room's background noise.
            for _ in range(calibration_blocks):
                block, overflowed = stream.read(block_size)

                if overflowed:
                    print("Warning: audio input overflow detected.")

                noise_levels.append(
                    float(np.sqrt(np.mean(np.square(block))))
                )

            if noise_levels:
                noise_floor = float(np.median(noise_levels))
                threshold = max(
                    MIN_SPEECH_THRESHOLD,
                    noise_floor * NOISE_MULTIPLIER
                )

            while True:
                block, overflowed = stream.read(block_size)

                if overflowed:
                    print("Warning: audio input overflow detected.")

                now = time.monotonic()

                if now - start_time >= MAX_RECORDING_SECONDS:
                    break

                block = block.copy()
                volume = float(np.sqrt(np.mean(np.square(block))))

                if not speech_detected:
                    pre_roll.append(block)

                    if len(pre_roll) > pre_roll_blocks:
                        pre_roll.pop(0)

                    if volume >= threshold:
                        speech_detected = True
                        recorded_audio.extend(pre_roll)
                        pre_roll.clear()
                        silence_duration = 0.0

                else:
                    recorded_audio.append(block)

                    if volume >= threshold:
                        silence_duration = 0.0
                    else:
                        silence_duration += block_duration

                        if silence_duration >= SILENCE_SECONDS:
                            break

                if (
                    not speech_detected
                    and now - start_time >= MAX_WAIT_FOR_SPEECH
                ):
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
