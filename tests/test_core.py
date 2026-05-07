from __future__ import annotations

import unittest

from voice_ai.api import api_health, api_nlp
from voice_ai.dialogue import DialogueManager
from voice_ai.nlp import RuleBasedNLU


class VoiceAICoreTests(unittest.TestCase):
    def test_nlu_detects_weather_and_date(self) -> None:
        result = RuleBasedNLU().analyze("What's the weather like today?")

        self.assertEqual(result.intent, "weather_inquiry")
        self.assertTrue(
            any(entity.entity == "date" and entity.value == "today" for entity in result.entities)
        )

    def test_dialogue_creates_reminder_response(self) -> None:
        turn = DialogueManager().respond("Set a reminder for tomorrow at 3 PM to call the client")

        self.assertEqual(turn["intent"], "set_reminder")
        self.assertIn("tomorrow at 3 pm", str(turn["response"]).lower())
        self.assertIn("call the client", str(turn["response"]).lower())

    def test_api_functions(self) -> None:
        self.assertEqual(api_health(), {"status": "ok"})
        self.assertEqual(api_nlp("Play some jazz music")["intent"], "play_music")


if __name__ == "__main__":
    unittest.main()
