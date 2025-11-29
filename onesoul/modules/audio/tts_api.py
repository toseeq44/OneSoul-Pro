"""Text-to-speech via API (TTS)."""


def build_tts_request(text: str, voice_style: str = "neutral", language: str = "en") -> dict:
    return {
        "text": text,
        "voice_style": voice_style,
        "language": language,
        "speed": 1.0,
        "pitch": 1.0,
    }
