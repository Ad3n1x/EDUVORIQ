"""Microphone recording and speech recognition for EDUVORIQ.

Groq transcription is used when GROQ_API_KEY is configured. Local Whisper is
kept as an offline fallback. Microphone capture remains local via sounddevice.
"""

import os
import time
import wave
from pathlib import Path

_model = None

SILENCE_SECONDS = 5.0
MAX_WAIT_FOR_SPEECH = 15.0
MAX_RECORDING_SECONDS = 120.0
NOISE_CALIBRATION_SECONDS = 0.6
MIN_SPEECH_THRESHOLD = 0.008
NOISE_MULTIPLIER = 2.5
MAX_SPEECH_THRESHOLD = 0.08
PRE_ROLL_SECONDS = 0.35
DEFAULT_SAMPLE_RATE = 16000
MAX_TRANSCRIPTION_BYTES = 25 * 1024 * 1024


def _load_environment():
    try:
        from dotenv import load_dotenv
        project_dir = Path(__file__).resolve().parents[2]
        env_file = project_dir / ".env"
        if env_file.is_file():
            load_dotenv(dotenv_path=env_file, override=False)
    except ImportError:
        pass


def _audio_dependencies():
    try:
        import numpy as np
        import sounddevice as sd
        from scipy.signal import resample_poly
    except ImportError as error:
        missing = getattr(error, "name", None) or "an audio dependency"
        return None, None, None, (
            f"Missing audio dependency: {missing}. Install with: "
            "python -m pip install numpy sounddevice scipy"
        )
    return np, sd, resample_poly, None


def _input_configuration(sd, requested_rate):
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
                sd.check_input_settings(device=device_id, channels=1, dtype="float32", samplerate=rate)
                return device_id, rate, None
            except Exception:
                continue
        return None, None, "The selected microphone does not support a usable recording sample rate."
    except Exception as error:
        return None, None, (
            "Could not initialise the microphone. Check the Windows input device "
            f"and microphone permission. Details: {error}"
        )


def _resample_audio(audio, source_rate, target_rate, np, resample_poly):
    audio = np.asarray(audio, dtype=np.float32).reshape(-1)
    if source_rate == target_rate or audio.size == 0:
        return audio
    import math
    divisor = math.gcd(int(source_rate), int(target_rate))
    return resample_poly(
        audio, int(target_rate) // divisor, int(source_rate) // divisor
    ).astype(np.float32)


def _save_wav(output_file, audio, sample_rate, np):
    absolute_path = os.path.abspath(os.path.expanduser(output_file))
    os.makedirs(os.path.dirname(absolute_path), exist_ok=True)
    pcm = (np.clip(audio, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(absolute_path, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(pcm.tobytes())
    return absolute_path


def record_audio(duration=None, output_file="recording.wav", sample_rate=DEFAULT_SAMPLE_RATE):
    """Record from the default microphone; duration=None uses silence detection."""
    if isinstance(duration, bool):
        return {"status": False, "message": "Recording duration must be a number of seconds."}
    if duration is not None:
        try:
            duration = float(duration)
        except (TypeError, ValueError):
            return {"status": False, "message": "Recording duration must be a number of seconds."}
        if duration <= 0 or duration > MAX_RECORDING_SECONDS:
            return {"status": False, "message": f"Recording duration must be between 0 and {int(MAX_RECORDING_SECONDS)} seconds."}
    try:
        sample_rate = int(sample_rate)
        if sample_rate <= 0:
            raise ValueError
    except (TypeError, ValueError):
        return {"status": False, "message": "Invalid output sample rate."}

    np, sd, resample_poly, dependency_error = _audio_dependencies()
    if dependency_error:
        return {"status": False, "message": dependency_error}

    # The dependency loader returns None values only on failure. The guard
    # above handles that case; these assertions narrow the types for Pylance.
    assert np is not None
    assert sd is not None
    assert resample_poly is not None

    device_id, capture_rate, device_error = _input_configuration(sd, sample_rate)
    if device_error:
        return {"status": False, "message": device_error}

    try:
        if duration is not None:
            frames = int(round(duration * capture_rate))
            audio = sd.rec(frames, samplerate=capture_rate, channels=1, dtype="float32", device=device_id)
            sd.wait()
            audio = _resample_audio(audio, capture_rate, sample_rate, np, resample_poly)
            if audio.size == 0:
                return {"status": False, "message": "The microphone returned an empty recording."}
            return {"status": True, "message": "Recording completed.", "file": _save_wav(output_file, audio, sample_rate, np)}

        block_size = max(256, int(capture_rate * 0.064))
        block_duration = block_size / capture_rate
        calibration_blocks = max(1, int(NOISE_CALIBRATION_SECONDS / block_duration))
        pre_roll_blocks = max(1, int(PRE_ROLL_SECONDS / block_duration))
        print("Listening... remain quiet briefly, then speak.")
        print("Recording stops after five seconds of silence.")

        noise_levels, pre_roll, recorded_audio = [], [], []
        speech_detected = False
        silence_duration = 0.0
        threshold = MIN_SPEECH_THRESHOLD

        with sd.InputStream(device=device_id, samplerate=capture_rate, channels=1, dtype="float32", blocksize=block_size) as stream:
            for _ in range(calibration_blocks):
                block, overflowed = stream.read(block_size)
                if overflowed:
                    print("Warning: microphone input overflow during calibration.")
                noise_levels.append(float(np.sqrt(np.mean(np.square(block)))))

            if noise_levels:
                noise_floor = float(np.median(noise_levels))
                threshold = min(MAX_SPEECH_THRESHOLD, max(MIN_SPEECH_THRESHOLD, noise_floor * NOISE_MULTIPLIER))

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
                    elif elapsed >= MAX_WAIT_FOR_SPEECH:
                        return {"status": False, "message": "No speech was detected within 15 seconds. Check the microphone input level and try again."}
                else:
                    recorded_audio.append(block)
                    silence_duration = 0.0 if volume >= threshold else silence_duration + block_duration
                    if silence_duration >= SILENCE_SECONDS:
                        break

        if not speech_detected or not recorded_audio:
            return {"status": False, "message": "No speech was detected."}
        audio = np.concatenate(recorded_audio, axis=0).reshape(-1)
        audio = _resample_audio(audio, capture_rate, sample_rate, np, resample_poly)
        if audio.size == 0:
            return {"status": False, "message": "The microphone returned an empty recording."}
        return {"status": True, "message": "Recording completed.", "file": _save_wav(output_file, audio, sample_rate, np)}
    except Exception as error:
        return {"status": False, "message": f"Microphone recording failed. Check the input device and Windows microphone permission. Details: {error}"}


def load_model(model_size="tiny"):
    """Load and cache local Whisper as an offline fallback."""
    global _model
    if _model is None:
        try:
            import whisper
        except ImportError as error:
            raise RuntimeError("Local Whisper is not installed. Run: python -m pip install openai-whisper") from error
        _model = whisper.load_model(model_size)
    return _model


def _transcribe_with_groq(audio_file, language=None):
    _load_environment()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")

    try:
        from groq import Groq
    except ImportError as error:
        raise RuntimeError("Groq SDK is missing. Run: python -m pip install groq") from error

    model = os.getenv("GROQ_STT_MODEL", "whisper-large-v3-turbo")
    with open(audio_file, "rb") as audio:
        options = {"file": (os.path.basename(audio_file), audio), "model": model, "response_format": "json"}
        if language:
            options["language"] = str(language).strip().lower()
        result = Groq(api_key=api_key).audio.transcriptions.create(**options)
    transcript = (getattr(result, "text", "") or "").strip()
    if not transcript:
        raise RuntimeError("Groq returned an empty transcription.")
    return {"status": True, "message": "Transcription successful.", "text": transcript, "language": language, "provider": "groq"}


def transcribe_audio(audio_file, language=None, model_size="tiny"):
    """Transcribe audio with Groq when configured, otherwise use local Whisper."""
    if not isinstance(audio_file, (str, os.PathLike)) or not os.path.isfile(audio_file):
        return {"status": False, "message": "Audio recording file was not found."}
    if os.path.getsize(audio_file) == 0:
        return {"status": False, "message": "Audio recording file is empty."}
    if os.path.getsize(audio_file) > MAX_TRANSCRIPTION_BYTES:
        return {"status": False, "message": "Audio file exceeds the 25 MB transcription limit."}

    _load_environment()
    groq_error = None
    if os.getenv("GROQ_API_KEY"):
        try:
            return _transcribe_with_groq(audio_file, language)
        except Exception as error:
            groq_error = str(error)

    try:
        model = load_model(model_size)
        result = model.transcribe(os.fspath(audio_file), language=language or None, fp16=False)
        transcript_value = result.get("text")
        transcript = transcript_value.strip() if isinstance(transcript_value, str) else ""
        if not transcript:
            return {"status": False, "message": "Whisper could not recognise speech in this recording."}
        return {"status": True, "message": "Transcription successful.", "text": transcript, "language": result.get("language"), "provider": "local-whisper"}
    except Exception as error:
        details = str(error)
        if "ffmpeg" in details.lower():
            details += " Install FFmpeg and ensure it is available on PATH."
        if groq_error:
            details = f"Groq transcription failed: {groq_error}. Local Whisper fallback failed: {details}"
        return {"status": False, "message": f"Speech transcription failed: {details}"}
