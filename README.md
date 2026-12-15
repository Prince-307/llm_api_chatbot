# AI Chatbot – LLM API Integration

A conversational AI chatbot built using Python, Flask, Streamlit, and the Google Gemini API. The application supports multi-turn conversations, independent conversation histories, and context window management.

## Features

- **LLM Integration:** Uses the Google Gemini API (`gemini-3.5-flash-lite` via `google-genai`) to generate responses.
- **Multi-turn Conversations:** Maintains conversation history across multiple messages.
- **Independent Conversations:** Uses unique UUIDs to separate conversations.
- **Context Window Management:** Sends only the latest 10 messages to the LLM (`MAX_HISTORY_MESSAGES = 10`).
- **System Prompt:** Defines the chatbot's identity, responsibilities, and response behaviour.
- **Error Handling:** Handles API authentication errors, rate limits, timeouts, connection failures, empty responses, and invalid requests.
- **Interactive Frontend:** Chat interface built with Streamlit (`streamlit_app.py`) connected to the Flask REST API.
- **Secure Configuration:** Stores API credentials in environment variables via `.env`.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend & frontend programming |
| Flask | REST API backend |
| Google Gemini API | LLM integration (`gemini-3.5-flash-lite`) |
| `google-genai` | Official Google Gemini Python SDK |
| Streamlit | Interactive chat UI |
| `requests` | Frontend-to-backend HTTP communication |
| `python-dotenv` | Environment variable management |

## Project Structure

```text
llm_api_chatbot/
├── app.py
├── config.py
├── llm_service.py
├── conversation_manager.py
├── streamlit_app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Prince-307/llm_api_chatbot.git
cd llm_api_chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your real API key to GitHub.

### 5. Run the application

Start the Flask backend in **Terminal 1**:

```bash
python app.py
```

Start the Streamlit frontend in **Terminal 2**:

```bash
streamlit run streamlit_app.py
```

Then open the URL shown by Streamlit (typically `http://localhost:8501`).

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| POST | `/conversation/new` | Creates a new conversation |
| POST | `/chat` | Sends a message in a conversation and receives an AI response |
| POST | `/chat/simple` | Single-turn chat without conversation history |
| DELETE | `/conversation/<conversation_id>` | Deletes a conversation |

### Example: Create a conversation

```http
POST /conversation/new
```

### Example: Send a message

```json
{
  "conversation_id": "YOUR_CONVERSATION_ID",
  "message": "Explain Python."
}
```

## Context Window Management

The application uses a last-N-messages strategy.

- Maximum messages sent to the LLM: `10`.
- Older messages are excluded from the API request via `get_recent_history()`.
- The complete conversation history remains in application memory (`get_history()`).
- The system prompt is included in every request.

This reduces unnecessary context and helps manage token consumption.

## Conversation Storage

Conversation histories are maintained using an in-memory Python dictionary, with UUIDs identifying individual conversations.

**Note:** Conversations are not persisted after the Flask application restarts.

## Error Handling

The application handles:

- Invalid Gemini API credentials (`401`/`403`).
- API rate limits (`429`).
- Request timeouts (`20s` client timeout / `408`/`504`).
- Network connection failures.
- Empty LLM responses.
- Invalid user input (`400`) and unknown conversation IDs (`404`).
- Unexpected server errors (`500` / `503`).

## Security

- API keys are stored in environment variables (`GEMINI_API_KEY` in `.env`).
- `.env` is excluded through `.gitignore`.

## Future Improvements

- Persistent conversation storage (e.g., SQLite or Redis).
- Streaming AI responses.
- Conversation summarization for long histories.
- User authentication.

## Author

Developed as part of the LLM API Integration assignment.

## License

This project is available for educational and learning purposes.
