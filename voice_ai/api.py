from __future__ import annotations

import json
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import urlparse

from . import __version__
from .dialogue import DialogueManager
from .nlp import RuleBasedNLU
from .stt import SpeechToText
from .tts import TextToSpeech

nlu = RuleBasedNLU()
dialogue = DialogueManager(nlu)
tts = TextToSpeech(enabled=False)
stt = SpeechToText()


def api_root() -> dict[str, object]:
    return {
        "name": "Voice AI Demonstrator",
        "version": __version__,
        "endpoints": ["/health", "/nlp", "/dialogue", "/tts", "/stt"],
    }


def api_health() -> dict[str, str]:
    return {"status": "ok"}


def api_nlp(text: str) -> dict[str, object]:
    result = nlu.analyze(text)
    return {
        "text": result.text,
        "intent": result.intent,
        "confidence": result.confidence,
        "entities": [asdict(entity) for entity in result.entities],
    }


def api_dialogue(text: str) -> dict[str, object]:
    return dialogue.respond(text)


def api_tts(text: str) -> bytes:
    return tts.synthesize_placeholder(text)


def api_stt(audio_bytes: bytes) -> dict[str, str]:
    return {"text": stt.transcribe_placeholder(audio_bytes)}


try:
    from fastapi import FastAPI, File, UploadFile
    from fastapi.responses import Response
    from pydantic import BaseModel, Field

    app: Any = FastAPI(
        title="Voice AI Demonstrator API",
        version=__version__,
        description="Offline-friendly API for voice AI demo workflows.",
    )

    class TextRequest(BaseModel):
        text: str = Field(..., min_length=1)

    @app.get("/")
    def root() -> dict[str, object]:
        return api_root()

    @app.get("/health")
    def health() -> dict[str, str]:
        return api_health()

    @app.post("/nlp")
    def analyze_text(request: TextRequest) -> dict[str, object]:
        return api_nlp(request.text)

    @app.post("/dialogue")
    def dialogue_turn(request: TextRequest) -> dict[str, object]:
        return api_dialogue(request.text)

    @app.post("/tts")
    def synthesize_speech(request: TextRequest) -> Response:
        return Response(
            content=api_tts(request.text),
            media_type="audio/wav",
            headers={"X-Voice-AI-Provider": "placeholder"},
        )

    @app.post("/stt")
    async def transcribe_audio(file: UploadFile = File(...)) -> dict[str, str]:
        return api_stt(await file.read())

except Exception:
    app = None


class StandardLibraryAPIHandler(BaseHTTPRequestHandler):
    server_version = "VoiceAIDemo/1.0"

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/":
            self._json(200, api_root())
        elif path == "/health":
            self._json(200, api_health())
        else:
            self._json(404, {"error": "Not found"})

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        body = self.rfile.read(int(self.headers.get("Content-Length", "0") or "0"))

        if path == "/nlp":
            payload = self._json_body(body)
            self._json(200, api_nlp(str(payload.get("text", ""))))
        elif path == "/dialogue":
            payload = self._json_body(body)
            self._json(200, api_dialogue(str(payload.get("text", ""))))
        elif path == "/tts":
            payload = self._json_body(body)
            self._bytes(200, api_tts(str(payload.get("text", ""))), "audio/wav")
        elif path == "/stt":
            self._json(200, api_stt(body))
        else:
            self._json(404, {"error": "Not found"})

    def log_message(self, format: str, *args: object) -> None:
        print(f"[API] {self.address_string()} - {format % args}")

    def _json_body(self, body: bytes) -> dict[str, object]:
        if not body:
            return {}
        try:
            parsed = json.loads(body.decode("utf-8"))
            return parsed if isinstance(parsed, dict) else {}
        except json.JSONDecodeError:
            return {}

    def _json(self, status: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self._bytes(status, body, "application/json")

    def _bytes(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_api(host: str = "0.0.0.0", port: int = 8000) -> None:
    if app is not None:
        import uvicorn

        uvicorn.run("voice_ai.api:app", host=host, port=port, reload=False)
        return

    server = ThreadingHTTPServer((host, port), StandardLibraryAPIHandler)
    print(f"Voice AI standard-library API running on http://{host}:{port}")
    print("Install requirements.txt to use the FastAPI implementation.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping API server.")
    finally:
        server.server_close()
