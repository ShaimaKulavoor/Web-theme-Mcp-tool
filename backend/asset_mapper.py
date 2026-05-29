from bs4 import BeautifulSoup
from typing import List, Dict
from urllib.parse import urljoin


class AssetMapper:
    def map(self, soup: BeautifulSoup, base_url: str) -> List[Dict]:
        assets = []
        
        # Images
        for img in soup.find_all('img'):
            src = img.get('src')
            if src:
                assets.append({
                    "type": "image",
                    "url": urljoin(base_url, src)
                })
        
        # Scripts
        for script in soup.find_all('script'):
            src = script.get('src')
            if src:
                assets.append({
                    "type": "script",
                    "url": urljoin(base_url, src)
                })
        
        # CSS
        for link in soup.find_all('link', rel='stylesheet'):
            href = link.get('href')
            if href:
                assets.append({
                    "type": "css",
                    "url": urljoin(base_url, href)
                })
        
        return assets