import os
from dotenv import load_dotenv
from groq import Groq

# .env फाइल लोड करा
load_dotenv()

# API Key मिळवा
api_key = os.getenv("GROQ_API_KEY")

# Testing साठी (नंतर ही line काढून टाक)
print("GROQ_API_KEY:", api_key)

# API Key नसल्यास error
if not api_key:
    raise ValueError(
        "❌ GROQ_API_KEY सापडली नाही. .env फाइल तपासा."
    )

# Groq Client
client = Groq(api_key=api_key)


def get_ai_response(user_message: str) -> str:
    """
    User चा message Groq AI कडे पाठवून response परत आणतो.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are KRUXORA AI, a smart, friendly, professional "
                    "AI assistant. Always answer clearly and helpfully."
                ),
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        temperature=0.7,
        max_tokens=1024,
    )

    return response.choices[0].message.content.strip()