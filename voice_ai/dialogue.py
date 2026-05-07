from __future__ import annotations

from dataclasses import asdict
from datetime import datetime

from .nlp import Entity, NLPResult, RuleBasedNLU


class DialogueManager:
    def __init__(self, nlu: RuleBasedNLU | None = None) -> None:
        self.nlu = nlu or RuleBasedNLU()
        self.turns: list[dict[str, str]] = []

    def respond(self, text: str) -> dict[str, object]:
        result = self.nlu.analyze(text)
        response = self._response_for(result)
        self.turns.append({"user": text, "assistant": response})
        return {
            "input": text,
            "response": response,
            "intent": result.intent,
            "confidence": result.confidence,
            "entities": [asdict(entity) for entity in result.entities],
        }

    def _response_for(self, result: NLPResult) -> str:
        entities = {entity.entity: entity.value for entity in result.entities}

        if result.intent == "greeting":
            return "Hello! How can I assist you today?"
        if result.intent == "weather_inquiry":
            day = entities.get("date", "today")
            return f"I can help check the weather for {day}. Connect a weather API key for live forecasts."
        if result.intent == "set_reminder":
            when = self._join_time(entities)
            task = entities.get("task", "your task")
            return f"I've noted a reminder for {when} to {task}."
        if result.intent == "make_call":
            person = entities.get("person_name", "that contact")
            return f"I would start a call with {person} once your phone integration is connected."
        if result.intent == "play_music":
            genre = entities.get("genre", "your selected")
            return f"Playing {genre} music would be routed to your preferred music service."
        if result.intent == "control_lights":
            action = entities.get("action", "adjust")
            location = entities.get("location", "selected room")
            return f"I would {action} the {location} lights through your smart home connector."
        if result.intent == "time_inquiry":
            return f"The current local time is {datetime.now().strftime('%I:%M %p')}."
        if result.intent == "goodbye":
            return "Goodbye. I will be here when you need me."
        return "I heard you. Could you rephrase that as a weather, reminder, call, music, or lights request?"

    def _join_time(self, entities: dict[str, str]) -> str:
        date = entities.get("date")
        time = entities.get("time")
        if date and time:
            return f"{date} at {time}"
        return date or time or "the requested time"
