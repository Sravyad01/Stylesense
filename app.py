from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-4o-mini"

@app.route("/api/fashion", methods=["POST"])
def fashion():
    data = request.json
    prompt = f"""
    User details:
    Gender: {data.get('gender')}
    Height: {data.get('height')}
    Size: {data.get('size')}
    Brands: {data.get('brands')}

    Give fashion advice, best colors, and outfit suggestions.
    """
    res = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return jsonify({"result": res.choices[0].message.content})

@app.route("/api/chat", methods=["POST"])
def chat():
    msg = request.json.get("message")
    res = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are GlowFit AI, a fashion assistant."},
            {"role": "user", "content": msg}
        ]
    )
    return jsonify({"reply": res.choices[0].message.content})

@app.route("/api/translate", methods=["POST"])
def translate():
    data = request.json
    prompt = f"Translate from {data.get('from')} to {data.get('to')}: {data.get('text')}"
    res = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return jsonify({"translated": res.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True)