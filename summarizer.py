import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


def clean_text(text: str) -> str:
    """
    Cleans and limits text before sending to the LLM.
    """
    text = text.replace("\n", " ")
    return text[:4000]  # safety limit


def summarize_text(text: str) -> str:
    """
    Summarizes text using ChatGPT.
    Falls back to mock summary if API key is missing
    or quota is exceeded.
    """

    if not client:
        return (
            "Mock summary (no API key):\n"
            "- This document describes a software project.\n"
            "- It explains the main structure and purpose.\n"
            "- Summary generated without external API access."
        )

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an assistant that summarizes technical documents "
                        "clearly and concisely for developers."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "Summarize the following document in clear bullet points:\n\n"
                        + text
                    )
                }
            ],
            temperature=0.3,
        )

        return response.choices[0].message.content

    except Exception as e:
        error_message = str(e)

        if "insufficient_quota" in error_message or "429" in error_message:
            return (
                "Mock summary (quota exceeded):\n"
                "- The document is a software project README.\n"
                "- It outlines the purpose, technologies, and setup steps.\n"
                "- This summary was generated in fallback mode due to API quota limits."
            )

        return f"Unexpected error while generating summary: {error_message}"
