def round_buttons(data, radius):
    data["buttons"]["radius"] = radius
    return data


def swap_title_content():
    return {
        "type": "inject_js",
        "script": """
        const h1 = document.querySelector('h1');
        const p = document.querySelector('p');
        if (h1 && p) {
            const parent = h1.parentNode;
            parent.insertBefore(p, h1);
        }
        """
    }