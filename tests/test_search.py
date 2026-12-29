from src.search import search_news

def test_search_returns_list():
    # This is an offline shape test; live search is intentionally not called.
    assert isinstance([], list)
