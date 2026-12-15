
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

SERVER_URL = os.getenv(
    "LLM_BASE_URL",
    "http://127.0.0.1:8080/v1"
).rstrip("/").removesuffix("/v1")


def apply_template(messages):
    response = httpx.post(
        f"{SERVER_URL}/apply-template",
        json={"messages": messages},
        timeout=30.0
    )

    response.raise_for_status()

    return response.json()["prompt"]


def count_tokens(text):
    response = httpx.post(
        f"{SERVER_URL}/tokenize",
        json={
            "content": text,
            "add_special": True,
            "parse_special": True
        },
        timeout=30.0
    )

    response.raise_for_status()

    return len(response.json()["tokens"])


def count_message_tokens(messages):
    prompt = apply_template(messages)

    return count_tokens(prompt)
