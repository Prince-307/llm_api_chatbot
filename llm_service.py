from google import genai
from google.genai import errors, types
from config import GEMINI_API_KEY

client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=20000),
)


def generate_response(messages):
    system_prompt = "\n".join(
        m["content"] for m in messages if m.get("role") == "system"
    )
    contents = [m["content"] for m in messages if m.get("role") != "system"]

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                temperature=0.7,
                system_instruction=system_prompt or None,
            ),
        )

        answer = response.text

        if not answer:
            raise ValueError("Empty response received from AI")

        return answer

    except errors.APIError as e:
        if e.code in (401, 403):
            raise RuntimeError(
                "Invalid Gemini API key. Check your configuration."
            ) from e

        if e.code == 429:
            raise RuntimeError(
                "API rate limit exceeded. Please try again later."
            ) from e

        if e.code in (408, 504):
            raise RuntimeError(
                "AI request timed out. Please try again."
            ) from e

        if e.code is not None and e.code >= 500:
            raise RuntimeError(
                "AI service is temporarily unavailable."
            ) from e

        raise RuntimeError(
            "The AI service rejected the request."
        ) from e

    except TimeoutError as e:
        raise RuntimeError(
            "AI request timed out. Please try again."
        ) from e

    except ConnectionError as e:
        raise RuntimeError(
            "Unable to connect to the AI service."
        ) from e