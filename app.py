from flask import Flask, request, jsonify, send_file
import requests
import os

app = Flask(__name__)

API_KEY = os.environ["GEMINI_API_KEY"]

@app.route("/")
def home():
    return send_file("w3.html")

@app.route("/chat", methods=["POST"])
def chat():

    msg = request.json["message"]

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": API_KEY
    }

    data = {
        "contents": [{
            "parts": [{"text": msg}]
        }]
    }

    try:
        response = requests.post(
            url, headers=headers, json=data, timeout=60
        )

        if response.status_code != 200:
            print("Google Error:", response.text)
            return jsonify({"reply": "API error. Check terminal."})

        result = response.json()
        reply = result["candidates"][0]["content"]["parts"][0]["text"]

    except Exception as e:
        print(e)
        reply = "Connection error"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run()