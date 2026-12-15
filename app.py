
from flask import Flask, request, jsonify
from llm_service import generate_response
from conversation_manager import (
    create_conversation,
    add_message,
    get_history,
    get_recent_history,
    get_all_conversation_ids,
    clear_conversation
)


app = Flask(__name__)


SYSTEM_PROMPT = """
You are a helpful AI assistant.

Your responsibilities:
1. Answer questions clearly.
2. Give simple explanations.
3. Remember information from previous messages
   in the current conversation.
4. Maintain a friendly and professional personality.
"""


@app.route("/")
def home():
    return "LLM Chatbot Backend Running!"


# Original single-turn chat endpoint preserved
@app.route("/chat/simple", methods=["POST"])
def chat_simple():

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


# Create new conversation
@app.route("/conversation/new", methods=["POST"])
def new_conversation():

    conversation_id = create_conversation()

    return jsonify({
        "conversation_id": conversation_id,
        "message": "New conversation created"
    })


# Send message
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    user_message = data.get("message")
    conversation_id = data.get("conversation_id")

    # Validate message
    if not isinstance(user_message, str) or not user_message.strip():

        return jsonify({
            "error": "Please provide a valid message."
        }), 400

    # Validate conversation ID
    if not isinstance(conversation_id, str) or not conversation_id.strip():

        return jsonify({
            "error": "Conversation ID is required."
        }), 400

    if conversation_id not in get_all_conversation_ids():

        return jsonify({
            "error": "Conversation not found."
        }), 404

    # Prepare messages without modifying stored history
    user_message = user_message.strip()

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + get_recent_history(conversation_id) + [
        {
            "role": "user",
            "content": user_message
        }
    ]

    try:

        # Generate AI response
        ai_response = generate_response(messages)

        # Save messages only after successful API response
        add_message(
            conversation_id,
            "user",
            user_message
        )

        add_message(
            conversation_id,
            "assistant",
            ai_response
        )

        return jsonify({
            "conversation_id": conversation_id,
            "response": ai_response
        }), 200

    except RuntimeError as e:

        app.logger.warning("LLM request failed: %s", e)

        return jsonify({
            "error": str(e)
        }), 503

    except Exception:

        app.logger.exception("Unexpected chatbot error")

        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


# Delete conversation
@app.route("/conversation/<conversation_id>", methods=["DELETE"])
def delete_conversation(conversation_id):

    clear_conversation(conversation_id)

    return jsonify({
        "message": "Conversation deleted"
    })


if __name__ == "__main__":
    app.run(debug=True)
