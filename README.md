# Voice AI Demonstrator

An offline-friendly Voice AI demo from Iterative AI Solutions. It showcases text-to-speech, speech-to-text fallback handling, natural language intent/entity extraction, dialogue management, and a REST API.

## Features

- Demo mode for screen recordings and client walkthroughs
- Interactive voice mode with microphone support when available
- Text fallback when microphone/audio dependencies are unavailable
- REST API with a standard-library server by default and FastAPI when dependencies are installed
- Tests, Dockerfile, Windows startup scripts, and pinned dependencies

## Quick Start

```powershell
python main.py --mode demo
```

For the full FastAPI stack and optional local voice packages:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run Modes

Demo:

```powershell
python main.py --mode demo
```

Interactive:

```powershell
python main.py --mode interactive
```

API:

```powershell
python main.py --mode api --host 127.0.0.1 --port 8000
```

Then open:

- `GET http://127.0.0.1:8000/`
- `GET http://127.0.0.1:8000/health`
- `POST http://127.0.0.1:8000/nlp`
- `POST http://127.0.0.1:8000/dialogue`
- `POST http://127.0.0.1:8000/tts`
- `POST http://127.0.0.1:8000/stt`

Example:

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:8000/nlp -Method Post -ContentType "application/json" -Body '{"text":"Turn on the living room lights"}'
```

## Windows One-Click Scripts

After installing dependencies, use:

- `scripts\run_demo.bat`
- `scripts\run_interactive.bat`
- `scripts\run_api.bat`

## Testing

```powershell
pytest
```

Or without third-party test dependencies:

```powershell
python -m unittest discover -s tests
```

## Notes

The default TTS and STT implementations are designed for demos and local development. The `/tts` and `/stt` endpoints return placeholder output so the API works without paid provider keys. Add production providers such as ElevenLabs, OpenAI, Google Cloud, or Amazon Polly behind the `TextToSpeech` and `SpeechToText` classes when you are ready to connect real services.

## LinkedIn Launch Draft

I just open-sourced a Voice AI Demonstrator showcasing the conversational AI capabilities we build at Iterative AI Solutions.

It demonstrates text-to-speech, speech-to-text readiness, intent/entity extraction, dialogue management, and API integration in one clean Python project.

Looking to implement voice AI in your business? Let us talk.

Hashtags: #VoiceAI #ConversationalAI #AIAgents #TextToSpeech #OpenSource #ArtificialIntelligence
