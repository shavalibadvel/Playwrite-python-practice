from keywords.engine import KeywordEngine

def test_search_keyword_driven(page):
    KeywordEngine(page).run("keywords/search.yaml")