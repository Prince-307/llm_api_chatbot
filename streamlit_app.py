import requests
import streamlit as st

BACKEND_URL = "http://127.0.0.1:5000"

st.set_page_config(page_title="AI Chatbot", page_icon="💬")


def create_new_conversation():
    """Request a new conversation ID from the Flask backend and reset chat state."""
    old_id = st.session_state.get("conversation_id")
    if old_id:
        try:
            requests.delete(f"{BACKEND_URL}/conversation/{old_id}", timeout=5)
        except requests.RequestException:
            pass

    response = requests.post(f"{BACKEND_URL}/conversation/new", timeout=5)
    response.raise_for_status()
    data = response.json()
    st.session_state.conversation_id = data["conversation_id"]
    st.session_state.messages = []


if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("AI Assistant")
    if st.button("+ New Chat", use_container_width=True):
        try:
            create_new_conversation()
            st.rerun()
        except requests.RequestException as exc:
            st.error(f"Could not start a new chat: {exc}")
    st.caption("Powered by Gemini")

st.title("AI Chatbot")

if st.session_state.conversation_id is None:
    try:
        create_new_conversation()
    except requests.RequestException:
        st.error(
            "Backend is not reachable at http://127.0.0.1:5000. "
            "Start it with: ./venv/bin/python app.py"
        )
        st.stop()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/chat",
                    json={
                        "conversation_id": st.session_state.conversation_id,
                        "message": prompt,
                    },
                    timeout=30,
                )
                data = response.json()

                if not response.ok:
                    st.error(data.get("error", "Something went wrong."))
                else:
                    reply = data["response"]
                    st.write(reply)
                    st.session_state.messages.append({"role": "user", "content": prompt})
                    st.session_state.messages.append({"role": "assistant", "content": reply})
            except requests.RequestException:
                st.error("Unable to reach the backend server. Please check that app.py is running.")
