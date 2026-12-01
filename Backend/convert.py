import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPEN_API_KEY"),
)


def convert_code(code: str, source_language: str, target_language: str):
    prompt = f"""
    Translate the following code from {source_language}
    to {target_language}.
    CRITICAL:
    - Return only the translated code.
    - Do not include Markdown code fences.
    - Preserve the original functionality.
    - Do not explain the code.
    Source code:
    {code}
    """
    response = client.chat.completions.create(
        model="liquid/lfm-3-1.7b:free",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content
