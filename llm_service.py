from google import genai
from google.genai import types
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(messages):
    system_prompt = "\n".join(
        m["content"] for m in messages if m.get("role") == "system"
    )
    contents = [m["content"] for m in messages if m.get("role") != "system"]

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=0.7,
            system_instruction=system_prompt or None,
        ),
    )

    return response.text