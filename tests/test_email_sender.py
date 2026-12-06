import json

from pulsedesk.email_sender import DigestSender, _mask


def test_mask_hides_most_of_the_address():
    assert _mask("dwight@example.com") == "dw***@example.com"
    assert _mask("not-an-email") == "***"


def test_subscribers_from_env(monkeypatch):
    monkeypatch.setenv("SUBSCRIBERS", "a@x.com, b@x.com,,")
    assert DigestSender()._load_subscribers() == ["a@x.com", "b@x.com"]


def test_subscribers_from_file(tmp_path, monkeypatch):
    monkeypatch.delenv("SUBSCRIBERS", raising=False)
    path = tmp_path / "subscribers.json"
    path.write_text(json.dumps({"subscribers": ["c@x.com"]}))
    monkeypatch.setenv("PULSEDESK_SUBSCRIBERS_FILE", str(path))
    assert DigestSender()._load_subscribers() == ["c@x.com"]
