from __future__ import annotations

from dataclasses import asdict

from .dialogue import DialogueManager
from .nlp import RuleBasedNLU
from .tts import TextToSpeech


def run_demo() -> None:
    nlu = RuleBasedNLU()
    dialogue = DialogueManager(nlu)
    tts = TextToSpeech(enabled=False)

    print("Voice AI Demonstrator - Capabilities Showcase")
    print("=" * 50)

    print("\n1. Testing Text-to-Speech...")
    tts.speak("Hello! I am the Voice AI Demonstrator from Iterative AI Solutions.")

    print("\n2. Speech-to-Text ready")
    print("[STT] Interactive mode can use a microphone when local audio support is installed.")

    print("\n3. Natural Language Processing capabilities:")
    examples = [
        "What's the weather like today?",
        "Set a reminder for tomorrow at 3 PM to call the client",
        "Call John Smith",
        "Play some jazz music",
        "Turn on the living room lights",
    ]
    for text in examples:
        result = nlu.analyze(text)
        entities = [asdict(entity) for entity in result.entities]
        print(f"   {text!r} -> Intent: {result.intent}, Entities: {entities}")

    print("\n4. Conversational Flow Demo:")
    conversation = [
        "Hello",
        "What's the weather like today?",
        "Set a reminder for tomorrow at 7 PM to book a table for two",
        "Play some jazz music",
        "That's all goodbye",
    ]
    for user_text in conversation:
        response = dialogue.respond(user_text)["response"]
        print(f"   User: {user_text}")
        print(f"   Bot:  {response}")

    print("\nDemonstration complete!")
    print("To run interactive mode: python main.py --mode interactive")
    print("To run API mode: python main.py --mode api")
