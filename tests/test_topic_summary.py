from src.topic_summary import best_score, summarize_topic


def test_summarizes_passing_topic():
    assert best_score([60, 88, 72]) == 88
    assert summarize_topic("Functions", [60, 88, 72]) == {
        "title": "Functions",
        "attempts": 3,
        "best_score": 88,
        "passed": True,
    }


def test_handles_no_attempts():
    assert best_score([]) is None
    assert summarize_topic("Functions", []) == {
        "title": "Functions",
        "attempts": 0,
        "best_score": None,
        "passed": False,
    }
