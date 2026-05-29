from bs4 import BeautifulSoup


class CapabilityDetector:
    def detect(self, soup: BeautifulSoup) -> Dict[str, bool]:
        text = soup.get_text().lower()
        
        forms = bool(soup.find('form'))
        authentication = 'login' in text or 'signup' in text or 'sign in' in text
        payments = 'payment' in text or 'checkout' in text or 'pay' in text
        search = bool(soup.find('input', {'type': 'search'}))
        
        return {
            "forms": forms,
            "authentication": authentication,
            "payments": payments,
            "search": search
        }