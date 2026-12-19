import yaml
from pages.home_page import HomePage

class KeywordEngine:
    def __init__(self, page):
        self.home = HomePage(page)
        self.actions = {
            "open_home": self.home.open,
            "search": self.home.search,
            "assert_search_text": self.home.expect_search_result,
            "assert_products_visible": self.home.expect_products_visible,
        }

    def run(self, yaml_path: str):
        with open(yaml_path) as f:
            steps = yaml.safe_load(f)
        for step in steps:
            fn = self.actions[step["keyword"]]
            params = step.get("params", {})
            fn(**params)