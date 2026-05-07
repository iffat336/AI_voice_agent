from __future__ import annotations


class SpeechToText:
    def listen_once(self, timeout: int = 5, phrase_time_limit: int = 8) -> str:
        try:
            import speech_recognition as sr
        except Exception:
            return input("[STT fallback] Type what you said: ").strip()

        recognizer = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("[STT] Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=0.4)
                audio = recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit,
                )
            return recognizer.recognize_google(audio)
        except Exception as exc:
            print(f"[STT warning] Microphone recognition failed: {exc}")
            return input("[STT fallback] Type your request: ").strip()

    def transcribe_placeholder(self, audio_bytes: bytes) -> str:
        if not audio_bytes:
            return ""
        return "Received audio bytes. Configure a production STT provider to transcribe this payload."
