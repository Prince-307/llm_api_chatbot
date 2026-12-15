import uuid

# Store all conversations
conversations = {}

# Maximum messages sent to the LLM
MAX_HISTORY_MESSAGES = 10


def create_conversation():

    conversation_id = str(uuid.uuid4())

    conversations[conversation_id] = []

    return conversation_id


def add_message(conversation_id, role, content):

    if conversation_id not in conversations:
        raise ValueError("Conversation not found")

    conversations[conversation_id].append({
        "role": role,
        "content": content
    })


def get_history(conversation_id):

    return conversations.get(conversation_id, [])


def clear_conversation(conversation_id):

    if conversation_id in conversations:
        del conversations[conversation_id]


def get_all_conversation_ids():
    return list(conversations.keys())


def get_recent_history(conversation_id):

    history = get_history(conversation_id)

    return history[-MAX_HISTORY_MESSAGES:]