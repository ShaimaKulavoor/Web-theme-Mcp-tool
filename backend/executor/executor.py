from tools.styling_tools import (
    change_background,
    change_text_color,
    change_title_color,
    change_content_color,
)
from tools.visibility_tools import hide_paragraphs
from tools.layout_tools import swap_title_content


def execute_action(plan):
    print("PLAN:", plan)

    if not isinstance(plan, dict):
        return {
            "type": "inject_js",
            "script": "console.warn('Invalid plan format');"
        }

    action = plan.get("action")

    if action == "change_background":
        return change_background(plan.get("value", "transparent"))

    if action == "change_text_color":
        return change_text_color(plan.get("value", "black"))

    if action == "change_title_color":
        return change_title_color(plan.get("value", "black"))

    if action == "change_content_color":
        return change_content_color(plan.get("value", "black"))

    if action == "hide_paragraphs":
        return hide_paragraphs()

    if action == "swap_title_content":
        return swap_title_content()

    if action == "swap_images":
        return {
            "type": "inject_js",
            "script": """
            const imgs = document.querySelectorAll('img');
            if (imgs.length >= 2) {
                const first = imgs[0];
                const second = imgs[1];
                const parent = first.parentNode;
                if (parent) {
                    parent.insertBefore(second, first);
                }
            }
            """
        }

    if action == "remove_image":
        return {
            "type": "inject_js",
            "script": """
            const img = document.querySelector('img');
            if (img) img.remove();
            """
        }

    if action == "remove_all_images":
        return {
            "type": "inject_js",
            "script": """
            document.querySelectorAll('img').forEach(img => img.remove());
            """
        }

    # Fallback no-op JS to keep contract
    return {
        "type": "inject_js",
        "script": "console.warn('No action executed (unknown action).');"
    }