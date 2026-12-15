
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
    timeout=120.0,
    max_retries=0
)

MODEL = os.environ["LLM_MODEL"]


def chat(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3,
        max_tokens=1024
    )

    if response.usage:
        print("\n--- TOKEN USAGE ---")
        print(f"Input: {response.usage.prompt_tokens}")
        print(f"Output: {response.usage.completion_tokens}")
        print(f"Totale: {response.usage.total_tokens}")

    print(f"Finish reason: {response.choices[0].finish_reason}")

    return response.choices[0].message.content
