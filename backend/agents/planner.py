from groq import Groq
from config import Config
import json
import re

SYSTEM_PROMPT = """
You are a UI agent planner.

Convert user input into JSON actions.

Available actions:
- change_background
- change_text_color
- change_title_color
- change_content_color
- swap_title_content
- swap_images
- remove_image
- remove_all_images
- hide_paragraphs

Return ONLY JSON like:
{
  "action": "change_background",
  "value": "black"
}
"""

SUPPORTED_ACTIONS = {
    "change_background",
    "change_text_color",
    "change_title_color",
    "change_content_color",
    "swap_title_content",
    "swap_images",
    "remove_image",
    "remove_all_images",
    "hide_paragraphs"
}


def _fallback_plan(user_input: str):
    text = (user_input or "").strip().lower()

    # change background
    m = re.search(r"(change|set|make)\s+background\s+(to\s+)?(.*)", text)
    if m:
        color = m.group(3).strip().strip(".'\"")
        if color:
            return {"action": "change_background", "value": color}

    # change title color
    m = re.search(r"(change|set|make)\s+title\s+color\s+(to\s+)?(.*)", text)
    if m:
        color = m.group(3).strip().strip(".'\"")
        if color:
            return {"action": "change_title_color", "value": color}

    # change content color
    m = re.search(r"(change|set|make)\s+content\s+color\s+(to\s+)?(.*)", text)
    if m:
        color = m.group(3).strip().strip(".'\"")
        if color:
            return {"action": "change_content_color", "value": color}

    # change text color (global)
    m = re.search(r"(change|set|make)\s+text\s+(color|colour)\s+(to\s+)?(.*)", text)
    if m:
        color = m.group(4).strip().strip(".'\"")
        if color:
            return {"action": "change_text_color", "value": color}

    # swap title and content
    if "swap" in text and "title" in text and "content" in text:
        return {"action": "swap_title_content", "value": None}

    # swap images
    if "swap images" in text or "swap image" in text:
        return {"action": "swap_images", "value": None}

    # remove all images
    if "remove all images" in text or "remove every image" in text:
        return {"action": "remove_all_images", "value": None}

    # remove first image
    if "remove image" in text or "delete image" in text:
        return {"action": "remove_image", "value": None}

    # hide paragraphs
    if "hide paragraphs" in text or "hide <p>" in text or "remove paragraphs" in text or "hide all p" in text:
        return {"action": "hide_paragraphs", "value": None}

    # Fallback safe action
    return {"action": "change_background", "value": "lightgrey"}


def _validate_plan(plan):
    if not isinstance(plan, dict):
        return False

    action = plan.get("action")
    if action not in SUPPORTED_ACTIONS:
        return False

    if action in ("change_background", "change_text_color", "change_title_color", "change_content_color"):
        val = plan.get("value")
        return isinstance(val, str) and val.strip() != ""

    if action in ("hide_paragraphs", "swap_title_content", "swap_images", "remove_image", "remove_all_images"):
        return True

    return False


def plan_action(user_input: str):
    user_input = (user_input or "").strip()
    if user_input == "":
        return {"action": "change_background", "value": "lightgrey"}

    # Try AI first if API key available
    groq_key = Config.GROQ_API_KEY
    if groq_key:
        try:
            client = Groq(api_key=groq_key)
            response = client.chat.completions.create(
                model="groq-0.1",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_input},
                ],
                max_tokens=80,
                temperature=0.2,
            )

            content = response.choices[0].message.content.strip()
            candidate = json.loads(content)

            if _validate_plan(candidate):
                return candidate
            else:
                print("Groq plan invalid, using fallback:", candidate)

        except Exception as e:
            print("Groq Error:", e)

    fallback = _fallback_plan(user_input)
    print("Fallback plan:", fallback)
    return fallback