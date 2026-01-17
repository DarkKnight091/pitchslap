from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PROMPT_TEMPLATE = """
You are PitchSlap.

Your job is to evaluate startup ideas with clarity and honesty.
No hype. No politeness. Clear reasoning.

Analyze the idea below and return the response in plain text with these sections:

Target Customer
Core Problem
Market Reality
Monetization
Major Risks
One Strong Pivot
Final Verdict (Kill, Iterate, or Pursue)

Startup Idea:
"""

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    idea = data.get("idea", "").strip()

    if not idea:
        return jsonify({"result": "No idea provided"}), 400

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=PROMPT_TEMPLATE + "\n" + idea
        )
        return jsonify({"result": response.text})
    except Exception as e:
        print("Gemini error:", e)
        return jsonify({"result": "Gemini error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)