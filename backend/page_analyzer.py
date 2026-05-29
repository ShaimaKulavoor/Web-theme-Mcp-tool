import uuid
from bs4 import BeautifulSoup
from .dom_walker import DOMWalker
from .element_classifier import ElementClassifier
from .tree_builder import TreeBuilder
from .style_extractor import StyleExtractor
from .asset_mapper import AssetMapper
from .link_extractor import LinkExtractor
from .spa_tracker import SPATracker
from .capability_detector import CapabilityDetector


class PageAnalyzer:
    def __init__(self):
        self.dom_walker = DOMWalker()
        self.element_classifier = ElementClassifier()
        self.tree_builder = TreeBuilder()
        self.style_extractor = StyleExtractor()
        self.asset_mapper = AssetMapper()
        self.link_extractor = LinkExtractor()
        self.spa_tracker = SPATracker()
        self.capability_detector = CapabilityDetector()

    def analyze(self, html: str, url: str) -> dict:
        soup = BeautifulSoup(html, 'html.parser')
        
        page_id = str(uuid.uuid4())
        title = self._extract_title(soup)
        language = self._extract_language(soup)
        
        # Get raw nodes and edges from DOMWalker
        raw_nodes, raw_edges = self.dom_walker.walk(soup)
        
        # Classify elements
        dom_nodes = self.element_classifier.classify(raw_nodes)
        
        # Build tree edges (refine if needed)
        dom_edges = self.tree_builder.build(raw_edges)
        
        # Extract styles
        style_nodes = self.style_extractor.extract(soup)
        
        # Map assets
        asset_nodes = self.asset_mapper.map(soup, url)
        
        # Extract links
        page_links = self.link_extractor.extract(soup, url)
        
        # Detect SPA
        is_spa = self.spa_tracker.detect(soup)
        
        # Detect capabilities
        capability = self.capability_detector.detect(soup)
        
        return {
            "pageId": page_id,
            "url": url,
            "title": title,
            "language": language,
            "domNodes": dom_nodes,
            "domEdges": dom_edges,
            "styleNodes": style_nodes,
            "assetNodes": asset_nodes,
            "pageLinks": page_links,
            "capability": capability,
            "isSPA": is_spa
        }
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        title_tag = soup.find('title')
        return title_tag.get_text().strip() if title_tag else ""
    
    def _extract_language(self, soup: BeautifulSoup) -> str:
        html_tag = soup.find('html')
        return html_tag.get('lang', 'en') if html_tag else 'en'