import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPEN_API_KEY"),
)


def predict_output(code: str, language: str):
    prompt = f"""
    Predict the output of the following {language} program.
    Requirements:
    - Do not execute the code.
    - Reason through the code and predict its output.
    - Show errors if the code would produce an error.
    - Return only the predicted output.
    - Do not include Markdown code fences.
    Code:
    {code}
    """

    response = client.chat.completions.create(
        model="liquid/lfm-3-1.7b:free",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content
