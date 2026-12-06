from pulsedesk.summarizer import ArticleSummarizer, Summary


def summarizer():
    return ArticleSummarizer(api_key="test-key")


def test_parse_summaries_reads_json_inside_extra_text():
    reply = 'Here you go:\n[{"title": "T", "brief": "B", "source": "S", "relevance_score": "0.8", "url": "https://a.com"}]\nDone.'
    result = summarizer()._parse_summaries(reply)
    assert result == [Summary("T", "B", "S", 0.8, "https://a.com")]


def test_parse_summaries_handles_bad_replies():
    s = summarizer()
    assert s._parse_summaries("") == []
    assert s._parse_summaries("no json here") == []
    assert s._parse_summaries("[not valid json]") == []
    bad_score = s._parse_summaries('[{"title": "T", "relevance_score": "high"}]')
    assert bad_score[0].relevance_score == 0.0


def test_filter_and_sort_by_relevance():
    s = summarizer()
    items = [Summary(str(n), "", "", score, "") for n, score in enumerate([0.5, 0.9, 0.6, 0.7])]
    kept = s.sort_by_relevance(s.filter_by_relevance(items, threshold=0.6))
    assert [i.relevance_score for i in kept] == [0.9, 0.7, 0.6]


def test_missing_api_key_raises(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    try:
        ArticleSummarizer()
    except ValueError as e:
        assert "GROQ_API_KEY" in str(e)
    else:
        raise AssertionError("expected ValueError")
