from bs4 import BeautifulSoup

from pulsedesk.scrapers import Article, ArticleAggregator, BaseScraper

CONFIG = {
    "url": "https://news.example.com/business/",
    "category": "Business",
    "selectors": {"article": "article", "title": "h2"},
}

HTML = """
<article><h2>Naira gains against the dollar this week</h2><a href="/naira-gains">Read</a></article>
<article><h2>Naira gains against the dollar this week</h2><a href="/duplicate">Read</a></article>
<article><h2>Too short</h2><a href="/short">Read</a></article>
<article><h2>Lagos startup raises seed round</h2><a href="https://other.com/story">Read</a></article>
<article><h2>Link that goes nowhere at all</h2><a href="#">Read</a></article>
"""


def scraper():
    return BaseScraper("example_news", CONFIG)


def test_normalize_url():
    s = scraper()
    assert s._normalize_url("/a/b") == "https://news.example.com/a/b"
    assert s._normalize_url("https://x.com/y") == "https://x.com/y"
    assert s._normalize_url("#") is None
    assert s._normalize_url("javascript:void(0)") is None
    assert s._normalize_url("mailto:a@b.com") is None


def test_extract_articles_skips_duplicates_short_titles_and_dead_links():
    articles = scraper()._extract_articles(BeautifulSoup(HTML, "html.parser"))
    assert [a.title for a in articles] == [
        "Naira gains against the dollar this week",
        "Lagos startup raises seed round",
    ]
    assert articles[0].url == "https://news.example.com/naira-gains"
    assert articles[0].source == "Example News"
    assert articles[0].category == "Business"


def test_title_fallback_when_no_article_blocks():
    html = '<div><h2><a href="/story">Fallback headline that is long enough</a></h2></div>'
    articles = scraper()._extract_articles(BeautifulSoup(html, "html.parser"))
    assert [a.url for a in articles] == ["https://news.example.com/story"]


def test_sent_history_filters_old_articles(tmp_path, monkeypatch):
    monkeypatch.setenv("PULSEDESK_HISTORY", str(tmp_path / "history.json"))
    agg = ArticleAggregator()
    old = Article("Old story that was already sent", "https://a.com/old", "A", "Tech")
    new = Article("Fresh story nobody has seen yet", "https://a.com/new", "A", "Tech")
    agg.mark_sent([old])
    monkeypatch.setattr(agg, "scrape_all", lambda: [old, new])
    assert agg.get_articles() == [new]
