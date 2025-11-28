from flask import Flask, render_template, request, jsonify

from chatbot.model import Chatbot

app = Flask(__name__)


chatbot = Chatbot(intents_path="data/intents.json")


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Empty message"}), 400

    reply = chatbot.get_response(message)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)


