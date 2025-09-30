#!/usr/bin/env python3
"""Simple CLI to greet Codex contributors."""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print a personalized greeting.")
    parser.add_argument(
        "--name",
        default="Codex",
        help="Name to greet (defaults to Codex).",
    )
    parser.add_argument(
        "--shout",
        action="store_true",
        help="Print the greeting in UPPERCASE.",
    )
    return parser.parse_args()


def build_greeting(name: str) -> str:
    return f"Hello, {name}"


def main() -> None:
    args = parse_args()
    greeting = build_greeting(args.name)
    if args.shout:
        greeting = greeting.upper()
    print(greeting)


if __name__ == "__main__":
    main()
