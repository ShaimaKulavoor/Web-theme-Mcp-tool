from flask import Flask, request, jsonify
from flask_cors import CORS
from agents.planner import plan_action
from executor.executor import execute_action
import json

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


@app.route("/process", methods=["POST"])
def process():
    try:
        data = request.get_json(force=True, silent=True) or {}

        user_input = data.get("input", "")
        ui_state = data.get("ui_state", {})

        if not isinstance(ui_state, dict):
            ui_state = {"error": "invalid ui_state"}

        with open("ui_state.json", "w", encoding="utf-8") as f:
            json.dump(ui_state, f, indent=2, ensure_ascii=False)

        plan = plan_action(user_input)
        result = execute_action(plan)

        if not isinstance(result, dict) or result.get("type") != "inject_js" or "script" not in result:
            result = {
                "type": "inject_js",
                "script": "console.warn('Backend generated invalid action; no-op fallback.');"
            }

        return jsonify(result)

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "type": "inject_js",
            "script": f"console.error('Server error: {str(e).replace('"', '\\"')}');"
        }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)