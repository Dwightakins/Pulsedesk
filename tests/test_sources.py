import json
from pathlib import Path

import pytest

from pulsedesk.scrapers import ScraperConfig, load_sources

SOURCES_FILE = Path(__file__).resolve().parent.parent / "pulsedesk" / "sources.json"
CATEGORIES = {"Tech", "Business", "Finance", "Entertainment"}


def test_shipped_sources_file_is_valid():
    sources = load_sources(SOURCES_FILE)
    assert len(sources) >= 1
    for key, cfg in sources.items():
        assert cfg["category"] in CATEGORIES, f"{key} has an unknown category"


def test_scraper_config_loads_default_file():
    assert ScraperConfig().SOURCES == load_sources(SOURCES_FILE)


def test_custom_sources_file(tmp_path):
    custom = tmp_path / "my_sources.json"
    custom.write_text(json.dumps({
        "example": {
            "url": "https://example.com",
            "category": "Tech",
            "selectors": {"article": "article", "title": "h2"},
        }
    }))
    assert list(ScraperConfig(str(custom)).SOURCES) == ["example"]


@pytest.mark.parametrize("bad, message", [
    ({}, "non-empty"),
    ({"x": {"url": "https://a.com", "category": "Tech"}}, "selectors"),
    ({"x": {"url": "https://a.com", "category": "Tech", "selectors": {"article": "a"}}}, "selectors.title"),
    ({"x": {"url": "a.com", "category": "Tech", "selectors": {"article": "a", "title": "h2"}}}, "http"),
])
def test_bad_sources_are_rejected(tmp_path, bad, message):
    path = tmp_path / "bad.json"
    path.write_text(json.dumps(bad))
    with pytest.raises(ValueError, match=message):
        load_sources(path)
