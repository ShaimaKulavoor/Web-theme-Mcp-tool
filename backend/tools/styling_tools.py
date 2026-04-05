def change_background(color):
    return {
        "type": "inject_js",
        "script": f"""
        document.body.style.backgroundColor = '{color}';
        """
    }


def change_text_color(color):
    return {
        "type": "inject_js",
        "script": f"""
        document.body.style.color = '{color}';
        const h1 = document.querySelector('h1');
        if (h1) h1.style.color = '{color}';
        const p = document.querySelector('p');
        if (p) p.style.color = '{color}';
        """
    }


def change_title_color(color):
    return {
        "type": "inject_js",
        "script": f"""
        const h1 = document.querySelector('h1');
        if (h1) h1.style.color = '{color}';
        """
    }


def change_content_color(color):
    return {
        "type": "inject_js",
        "script": f"""
        const p = document.querySelector('p');
        if (p) p.style.color = '{color}';
        """
    }