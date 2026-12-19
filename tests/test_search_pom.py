import json
import pytest
from pages.home_page import HomePage

with open("data/search_keywords.json") as f:
    CASES = json.load(f)

@pytest.mark.parametrize("case", CASES, ids=lambda c: c["keyword"])
def test_search_data_driven(page, case):
    home = HomePage(page)
    home.open()
    home.search(case["keyword"])

    if case["expect_results"]:
        home.expect_products_visible(1)
    else:
        home.expect_search_result(case["keyword"])