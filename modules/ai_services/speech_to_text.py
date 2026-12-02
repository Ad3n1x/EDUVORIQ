"""Microphone recording and local Whisper speech recognition for EDUVORIQ."""

import os
import time
import wave


_model = None

# Recording behaviour is managed internally by this module.
SILENCE_SECONDS = 5.0
MAX_WAIT_FOR_SPEECH = 15.0
MAX_RECORDING_SECONDS = 120.0
NOISE_CALIBRATION_SECONDS = 0.6
MIN_SPEECH_THRESHOLD = 0.008
NOISE_MULTIPLIER = 2.5
MAX_SPEECH_THRESHOLD = 0.08
PRE_ROLL_SECONDS = 0.35
DEFAULT_SAMPLE_RATE = 16000


def _audio_dependencies():
    """Load optional audio packages lazily so other EDUVORIQ menus can start."""
    try:
        import numpy as np
        import sounddevice as sd
        from scipy.signal import resample_poly
    except ImportError as error:
        missing = getattr(error, "name", None) or "an audio dependency"
        return None, None, None, (
            f"Missing audio dependency: {missing}. Install the STT packages "
            "with: python -m pip install numpy sounddevice scipy openai-whisper"
        )

    return np, sd, resample_poly, None


def _input_configuration(sd, requested_rate):
    """Find a usable default microphone and a rate supported by that device."""
    try:
        device_id = sd.default.device[0]
        if device_id is None or int(device_id) < 0:
            device_id = None

        device_info = sd.query_devices(device=device_id, kind="input")
        if int(device_info.get("max_input_channels", 0)) < 1:
            return None, None, "No microphone/input device is available."

        default_rate = int(round(float(device_info.get("default_samplerate") or requested_rate)))
        candidates = []
        for rate in (default_rate, requested_rate, 48000, 44100, 32000, 16000):
            if rate > 0 and rate not in candidates:
                candidates.append(rate)

        for rate in candidates:
            try:
                sd.check_input_settings(
                    device=device_id,
                    channels=1,
                    dtype="float32",
                    samplerate=rate
                )
                return device_id, rate, None
            except Exception:
                continue

        return (
            None,
            None,
            "The selected microphone does not support a usable recording sample rate."
        )

    except Exception as error:
        return (
            None,
            None,
            "Could not initialise the microphone. Check that Windows has a "
            f"working input device and microphone permission. Details: {error}"
        )


def _resample_audio(audio, source_rate, target_rate, np, resample_poly):
    """Convert microphone audio to Whisper's standard 16 kHz sample rate."""
    audio = np.asarray(audio, dtype=np.float32).reshape(-1)

    if source_rate == target_rate or audio.size == 0:
        return audio

    # Reduce the rate ratio before resampling to keep the operation efficient.
    import math

    divisor = math.gcd(int(source_rate), int(target_rate))
    up = int(target_rate) // divisor
    down = int(source_rate) // divisor
    return resample_poly(audio, up, down).astype(np.float32)


def _save_wav(output_file, audio, sample_rate, np):
    """Write mono 16-bit PCM WAV using Python's standard library."""
    absolute_path = os.path.abspath(os.path.expanduser(output_file))
    parent = os.path.dirname(absolute_path)
    os.makedirs(parent, exist_ok=True)

    pcm = np.clip(audio, -1.0, 1.0)
    pcm = (pcm * 32767.0).astype(np.int16)

    with wave.open(absolute_path, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(pcm.tobytes())

    return absolute_path


def record_audio(duration=None, output_file="recording.wav", sample_rate=DEFAULT_SAMPLE_RATE):
    """
    Record from the default microphone and save a Whisper-compatible WAV.

    With duration=None, wait for speech and stop after five seconds of silence.
    With a positive duration, record for that fixed number of seconds.
    """
    if isinstance(duration, bool):
        return {"status": False, "message": "Recording duration must be a number of seconds."}

    if duration is not None:
        try:
            duration = float(duration)
        except (TypeError, ValueError):
            return {"status": False, "message": "Recording duration must be a number of seconds."}

        if duration <= 0:
            return {"status": False, "message": "Recording duration must be positive."}

        if duration > MAX_RECORDING_SECONDS:
            return {
                "status": False,
                "message": f"Recording cannot exceed {int(MAX_RECORDING_SECONDS)} seconds."
            }

    try:
        sample_rate = int(sample_rate)
        if sample_rate <= 0:
            return {"status": False, "message": "Invalid output sample rate."}
    except (TypeError, ValueError):
        return {"status": False, "message": "Invalid output sample rate."}

    np, sd, resample_poly, dependency_error = _audio_dependencies()
    if dependency_error:
        return {"status": False, "message": dependency_error}

    device_id, capture_rate, device_error = _input_configuration(sd, sample_rate)
    if device_error:
        return {"status": False, "message": device_error}

    try:
        if duration is not None:
            frames = int(round(duration * capture_rate))
            audio = sd.rec(
                frames,
                samplerate=capture_rate,
                channels=1,
                dtype="float32",
                device=device_id
            )
            sd.wait()
            audio = _resample_audio(audio, capture_rate, sample_rate, np, resample_poly)
            saved_path = _save_wav(output_file, audio, sample_rate, np)

            return {
                "status": True,
                "message": "Recording completed.",
                "file": saved_path
            }

        block_size = max(256, int(capture_rate * 0.064))
        block_duration = block_size / capture_rate
        calibration_blocks = max(1, int(NOISE_CALIBRATION_SECONDS / block_duration))
        pre_roll_blocks = max(1, int(PRE_ROLL_SECONDS / block_duration))

        print("Listening... remain quiet briefly, then speak.")
        print("Recording stops after five seconds of silence.")

        noise_levels = []
        pre_roll = []
        recorded_audio = []
        speech_detected = False
        silence_duration = 0.0
        threshold = MIN_SPEECH_THRESHOLD

        with sd.InputStream(
            device=device_id,
            samplerate=capture_rate,
            channels=1,
            dtype="float32",
            blocksize=block_size
        ) as stream:
            # Estimate background noise before starting the speech timeout.
            for _ in range(calibration_blocks):
                block, overflowed = stream.read(block_size)
                if overflowed:
                    print("Warning: microphone input overflow during calibration.")
                level = float(np.sqrt(np.mean(np.square(block))))
                noise_levels.append(level)

            if noise_levels:
                noise_floor = float(np.median(noise_levels))
                threshold = min(
                    MAX_SPEECH_THRESHOLD,
                    max(MIN_SPEECH_THRESHOLD, noise_floor * NOISE_MULTIPLIER)
                )

            listen_started = time.monotonic()

            while True:
                block, overflowed = stream.read(block_size)
                if overflowed:
                    print("Warning: microphone input overflow; a small audio section may be missing.")

                block = block.copy()
                volume = float(np.sqrt(np.mean(np.square(block))))
                elapsed = time.monotonic() - listen_started

                if elapsed >= MAX_RECORDING_SECONDS:
                    break

                if not speech_detected:
                    pre_roll.append(block)
                    if len(pre_roll) > pre_roll_blocks:
                        pre_roll.pop(0)

                    if volume >= threshold:
                        speech_detected = True
                        recorded_audio.extend(pre_roll)
                        pre_roll.clear()
                        silence_duration = 0.0
                    elif elapsed >= MAX_WAIT_FOR_SPEECH:
                        return {
                            "status": False,
                            "message": (
                                "No speech was detected within 15 seconds. "
                                "Check your microphone input level and try again."
                            )
                        }
                else:
                    recorded_audio.append(block)

                    if volume >= threshold:
                        silence_duration = 0.0
                    else:
                        silence_duration += block_duration

                    if silence_duration >= SILENCE_SECONDS:
                        break

        if not speech_detected or not recorded_audio:
            return {"status": False, "message": "No speech was detected."}

        audio = np.concatenate(recorded_audio, axis=0).reshape(-1)
        audio = _resample_audio(audio, capture_rate, sample_rate, np, resample_poly)

        if audio.size == 0:
            return {"status": False, "message": "The microphone returned an empty recording."}

        saved_path = _save_wav(output_file, audio, sample_rate, np)
        return {
            "status": True,
            "message": "Recording completed.",
            "file": saved_path
        }

    except Exception as error:
        details = str(error)
        return {
            "status": False,
            "message": (
                "Microphone recording failed. Check that the correct input device "
                "is selected, it is not being used exclusively by another app, "
                f"and Windows microphone access is enabled. Details: {details}"
            )
        }


def load_model(model_size="tiny"):
    """Load and cache the local Whisper model."""
    global _model

    if _model is None:
        try:
            import whisper
        except ImportError as error:
            raise RuntimeError(
                "Whisper is not installed. Run: "
                "python -m pip install openai-whisper"
            ) from error

        _model = whisper.load_model(model_size)

    return _model


def transcribe_audio(audio_file, language=None, model_size="tiny"):
    """Transcribe a WAV recording with the local Whisper model."""
    try:
        if not audio_file or not os.path.isfile(audio_file):
            return {"status": False, "message": "Audio recording file was not found."}

        if os.path.getsize(audio_file) == 0:
            return {"status": False, "message": "Audio recording file is empty."}

        model = load_model(model_size)
        result = model.transcribe(
            audio_file,
            language=language or None,
            fp16=False
        )

        text = (result.get("text") or "").strip()
        if not text:
            return {
                "status": False,
                "message": "Whisper could not recognise speech in this recording."
            }

        return {
            "status": True,
            "message": "Transcription successful.",
            "text": text,
            "language": result.get("language")
        }

    except Exception as error:
        details = str(error)
        if "ffmpeg" in details.lower():
            details += " Install FFmpeg and ensure it is available on PATH."
        return {
            "status": False,
            "message": f"Speech transcription failed: {details}"
        }
