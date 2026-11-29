
from google import genai
from google.genai import types
from gtts import gTTS
from io import BytesIO


VOICE_MODEL = "gemini-3.8-flash"
TTS_LANGUAGE = "en"


def process_voice_question(api_key, audio_bytes):
    """
    Convert a voice recording into a question
    and generate an invoice-security answer.
    """

    if not api_key:
        return "Gemini API key is missing."

    try:
        client = genai.Client(api_key=api_key)

        audio_part = types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav"
        )

        prompt = """
You are INJEXIS, an invoice security assistant.

Listen to the user's spoken question.
Understand what they are asking and answer clearly.

Focus on invoice safety, payment risks,
vendor verification and fraud prevention.

Do not claim that an invoice or vendor is safe
without sufficient evidence.

If the question is unclear, ask the user to repeat it.

Return a helpful answer in simple English.
"""

        response = client.models.generate_content(
            model=VOICE_MODEL,
            contents=[prompt, audio_part]
        )

        return response.text or "I could not understand the question."

    except Exception as error:
        return f"Voice processing failed: {error}"


def generate_voice_response(text):
    """
    Convert the AI response into spoken audio.
    """

    try:
        audio_buffer = BytesIO()

        speech = gTTS(
            text=text,
            lang=TTS_LANGUAGE
        )

        speech.write_to_fp(audio_buffer)

        audio_buffer.seek(0)

        return audio_buffer.getvalue()

    except Exception as error:
        return None
