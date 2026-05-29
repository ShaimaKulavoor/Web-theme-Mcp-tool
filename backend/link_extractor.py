from bs4 import BeautifulSoup
from typing import List, Dict
from urllib.parse import urljoin, urlparse


class LinkExtractor:
    def extract(self, soup: BeautifulSoup, base_url: str) -> List[Dict]:
        links = []
        base_domain = urlparse(base_url).netloc
        
        for a in soup.find_all('a'):
            href = a.get('href')
            if href:
                full_url = urljoin(base_url, href)
                text = a.get_text().strip()[:100]
                internal = urlparse(full_url).netloc == base_domain
                links.append({
                    "href": full_url,
                    "text": text,
                    "internal": internal
                })
        
        return links