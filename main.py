from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Voice AI Demonstrator for STT, TTS, NLP, dialogue, and API workflows."
    )
    parser.add_argument(
        "--mode",
        choices=("demo", "interactive", "api"),
        default="demo",
        help="Execution mode. Defaults to demo.",
    )
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host for API mode.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port for API mode.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.mode == "demo":
        from voice_ai.demo import run_demo

        run_demo()
    elif args.mode == "interactive":
        from voice_ai.interactive import run_interactive

        run_interactive()
    elif args.mode == "api":
        from voice_ai.api import run_api

        run_api(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
