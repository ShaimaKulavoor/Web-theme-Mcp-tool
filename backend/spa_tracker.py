from bs4 import BeautifulSoup


class SPATracker:
    SPA_KEYWORDS = ['react', 'vue', 'angular', 'svelte', 'ember']
    
    def detect(self, soup: BeautifulSoup) -> bool:
        scripts = soup.find_all('script')
        script_count = len(scripts)
        
        # If many scripts, likely SPA
        if script_count > 10:
            return True
        
        # Check for SPA keywords in src
        for script in scripts:
            src = script.get('src', '').lower()
            if any(keyword in src for keyword in self.SPA_KEYWORDS):
                return True
        
        return False