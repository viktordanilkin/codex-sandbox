from __future__ import annotations

import sys

from hello import build_greeting, main


def test_build_greeting_returns_expected_text() -> None:
    assert build_greeting("Codex") == "Hello, Codex"


def test_main_prints_custom_name(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["hello.py", "--name", "Viktor"])

    main()

    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, Viktor"
