from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Entity:
    entity: str
    value: str


@dataclass(frozen=True)
class NLPResult:
    text: str
    intent: str
    confidence: float
    entities: list[Entity]


class RuleBasedNLU:
    """Small deterministic NLU layer for demos and offline development."""

    _INTENT_PATTERNS: tuple[tuple[str, float, tuple[str, ...]], ...] = (
        ("weather_inquiry", 0.94, ("weather", "forecast", "temperature", "rain")),
        ("set_reminder", 0.92, ("remind", "reminder", "remember", "set an alarm")),
        ("make_call", 0.91, ("call ", "phone ", "dial ")),
        ("play_music", 0.9, ("play ", "music", "song", "jazz", "playlist")),
        ("control_lights", 0.93, ("light", "lights", "lamp", "turn on", "turn off")),
        ("time_inquiry", 0.95, ("time", "clock")),
        ("goodbye", 0.96, ("bye", "goodbye", "exit", "quit", "stop listening")),
        ("greeting", 0.95, ("hello", "hi", "hey assistant", "hey")),
    )

    def analyze(self, text: str) -> NLPResult:
        normalized = text.strip()
        lowered = normalized.lower()
        intent = "unknown"
        confidence = 0.35

        for candidate, score, patterns in self._INTENT_PATTERNS:
            if any(pattern in lowered for pattern in patterns):
                intent = candidate
                confidence = score
                break

        entities = self._extract_entities(normalized)
        return NLPResult(
            text=normalized,
            intent=intent,
            confidence=confidence,
            entities=entities,
        )

    def _extract_entities(self, text: str) -> list[Entity]:
        lowered = text.lower()
        entities: list[Entity] = []

        date_match = re.search(r"\b(today|tomorrow|tonight|next week|next monday|next friday)\b", lowered)
        if date_match:
            entities.append(Entity("date", date_match.group(1)))

        time_match = re.search(r"\b(?:at\s+)?(\d{1,2}(?::\d{2})?\s*(?:am|pm)?)\b", lowered)
        if time_match:
            entities.append(Entity("time", time_match.group(1).strip()))

        genre_match = re.search(r"\b(jazz|pop|rock|lofi|classical|hip hop|country)\b", lowered)
        if genre_match:
            entities.append(Entity("genre", genre_match.group(1)))

        light_match = re.search(r"\b(turn on|turn off|dim|brighten)\b", lowered)
        if light_match:
            entities.append(Entity("action", light_match.group(1)))

        location_match = re.search(r"\b(?:in|on|for|the)\s+([a-z ]+?)\s+(?:lights?|lamp)\b", lowered)
        if location_match:
            entities.append(Entity("location", location_match.group(1).strip()))
        else:
            room_match = re.search(r"\b(living room|bedroom|kitchen|office|hallway)\b", lowered)
            if room_match:
                entities.append(Entity("location", room_match.group(1)))

        call_match = re.search(r"\b(?:call|phone|dial)\s+([a-z][a-z ]+)\b", text, re.IGNORECASE)
        if call_match:
            entities.append(Entity("person_name", call_match.group(1).strip()))

        reminder_match = re.search(r"\b(?:to|that I should)\s+(.+)$", text, re.IGNORECASE)
        if reminder_match and ("remind" in lowered or "reminder" in lowered):
            entities.append(Entity("task", reminder_match.group(1).strip()))

        return entities
