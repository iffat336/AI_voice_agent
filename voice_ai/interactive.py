from __future__ import annotations

from .dialogue import DialogueManager
from .stt import SpeechToText
from .tts import TextToSpeech


WAKE_WORDS = ("hey assistant", "assistant")


def run_interactive() -> None:
    stt = SpeechToText()
    tts = TextToSpeech(enabled=True)
    dialogue = DialogueManager()

    print("Voice AI Assistant is ready. Say 'Hey Assistant' to wake me up.")
    print("Press Ctrl+C to exit.")

    awake = False
    try:
        while True:
            text = stt.listen_once()
            if not text:
                continue

            lowered = text.lower()
            if not awake:
                if any(wake_word in lowered for wake_word in WAKE_WORDS):
                    awake = True
                    tts.speak("Hello! How can I help you?")
                else:
                    print(f"[Heard] {text}")
                continue

            turn = dialogue.respond(text)
            tts.speak(str(turn["response"]))
            if turn["intent"] == "goodbye":
                awake = False
    except KeyboardInterrupt:
        print("\nExiting interactive mode.")
