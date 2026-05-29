from typing import List, Dict


class ElementClassifier:
    INTERACTIVE_TAGS = {'A', 'BUTTON', 'INPUT', 'SELECT', 'TEXTAREA'}
    
    def classify(self, nodes: List[Dict]) -> List[Dict]:
        for node in nodes:
            tag = node['tag']
            attrs = node['attributes']
            
            is_interactive = (
                tag in self.INTERACTIVE_TAGS or
                'onclick' in attrs or
                'href' in attrs or
                attrs.get('role') == 'button'
            )
            node['isInteractive'] = is_interactive
        
        return nodes