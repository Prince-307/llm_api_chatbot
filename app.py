from flask import Flask, request, jsonify
from llm_service import generate_response

app = Flask(__name__)


@app.route("/")
def home():
    return "LLM Chatbot Backend Running!"


@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        user_message = data.get("message")

        if not user_message:
            return jsonify({
                "error": "Message is required"
            }), 400

        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Give clear and simple answers."
            },
            {
                "role": "user",
                "content": user_message
            }
        ]

        ai_response = generate_response(messages)

        return jsonify({
            "response": ai_response
        })

    except Exception:
        app.logger.exception("Chat API request failed")
        return jsonify({
            "error": "Unable to generate response. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)