def hide_paragraphs():
    return {
        "type": "inject_js",
        "script": """
        document.querySelectorAll('p').forEach(p => p.style.display='none');
        """
    }