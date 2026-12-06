import sys

import pytest

from pulsedesk import cli


def test_help_works_without_api_keys(monkeypatch, capsys):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.setattr(sys, "argv", ["pulsedesk", "--help"])
    cli.main()
    assert "pulsedesk --now" in capsys.readouterr().out


def test_missing_key_gives_setup_message(monkeypatch, capsys):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.setattr(sys, "argv", ["pulsedesk", "--now"])
    with pytest.raises(SystemExit) as exit_info:
        cli.main()
    assert exit_info.value.code == 1
    assert ".env.example" in capsys.readouterr().out
