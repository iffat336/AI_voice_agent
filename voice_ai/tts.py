from __future__ import annotations


class TextToSpeech:
    def __init__(self, enabled: bool = True) -> None:
        self.enabled = enabled
        self._engine = None
        if enabled:
            self._engine = self._load_engine()

    def speak(self, text: str) -> None:
        print(f"[TTS] {text}")
        if not self._engine:
            return
        try:
            self._engine.say(text)
            self._engine.runAndWait()
        except Exception as exc:
            print(f"[TTS warning] Local voice playback failed: {exc}")

    def synthesize_placeholder(self, text: str) -> bytes:
        return f"VOICE_AI_PLACEHOLDER_AUDIO:{text}".encode("utf-8")

    def _load_engine(self):
        try:
            import pyttsx3

            return pyttsx3.init()
        except Exception:
            return None
