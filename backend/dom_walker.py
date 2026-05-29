from bs4 import BeautifulSoup, Tag
from typing import List, Dict, Tuple
import uuid


class DOMWalker:
    SKIP_TAGS = {'script', 'style', 'meta', 'link', 'noscript'}
    MAX_DEPTH = 30
    MAX_NODES = 200

    def walk(self, soup: BeautifulSoup) -> Tuple[List[Dict], List[Dict]]:
        nodes = []
        edges = []
        visited = set()
        node_count = 0
        
        def traverse(element: Tag, parent_id: str = None, depth: int = 0):
            nonlocal node_count
            if depth > self.MAX_DEPTH or node_count >= self.MAX_NODES:
                return
            
            if element in visited:
                return
            visited.add(element)
            
            # Skip unwanted tags
            if element.name in self.SKIP_TAGS:
                return
            
            # Generate node
            node_id = str(uuid.uuid4())
            text = element.get_text().strip()
            if text:
                text = text[:100]
            else:
                text = ""
            
            node = {
                "id": node_id,
                "tag": element.name.upper(),
                "attributes": dict(element.attrs),
                "text": text,
                "isInteractive": False  # Will be set by classifier
            }
            nodes.append(node)
            node_count += 1
            
            # Add edge if parent exists
            if parent_id:
                edges.append({"source": parent_id, "target": node_id})
            
            # Traverse children
            for child in element.children:
                if isinstance(child, Tag):
                    traverse(child, node_id, depth + 1)
        
        # Start from body or html
        body = soup.find('body')
        if body:
            traverse(body)
        else:
            html = soup.find('html')
            if html:
                traverse(html)
        
        return nodes, edges