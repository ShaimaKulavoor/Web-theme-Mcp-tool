from bs4 import BeautifulSoup
from typing import List


class StyleExtractor:
    def extract(self, soup: BeautifulSoup) -> List:
        # For now, return empty. Could extract CSS rules or inline styles.
        return []