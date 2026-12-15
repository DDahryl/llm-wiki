
import sqlite3
import httpx

from context import build_context, INPUT_BUDGET
from llm_client import chat
from memory import (
    init_db,
    create_conversation,
    save_turn,
    get_messages,
    list_conversations
)
from openai import (
    APIConnectionError,
    APITimeoutError,
    APIStatusError
)

SYSTEM_PROMPT = {
    "role": "system",
    "content": "Sei un assistente personale. Rispondi in italiano, in modo breve e diretto. /no_think"
}

init_db()

print("LLM Wiki Client v0.4.0")
print("\nConversazioni disponibili:")

conversations = list_conversations()

for conv_id, title, created_at in conversations:
    print(f"[{conv_id}] {title} - {created_at}")

print("[0] Nuova conversazione")

while True:
    choice = input("\nSeleziona conversazione: ").strip()

    if choice == "0":
        title = input("Titolo: ").strip()
        conversation_id = create_conversation(
            title or "Nuova conversazione"
        )
        break

    if choice.isdigit():
        conversation_id = int(choice)

        if any(c[0] == conversation_id for c in conversations):
            break

    print("Conversazione non valida.")

messages = [SYSTEM_PROMPT] + get_messages(conversation_id)

print(f"\nSessione attiva: {conversation_id}")
print("Scrivi 'exit' per uscire.\n")

while True:
    user_input = input("Tu: ").strip()

    if user_input.lower() == "exit":
        break

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    print("\nAI: Elaborazione in corso...")

    try:
        context, token_count = build_context(messages)

        print(f"Messaggi nello storico: {len(messages)}")
        print(f"Messaggi inviati al modello: {len(context)}")
        print(f"Token contesto stimati: {token_count}/{INPUT_BUDGET}")

        answer = chat(context)

    except ValueError as error:
        print(f"ERRORE CONTESTO: {error}")
        messages.pop()
        continue

    except httpx.HTTPError as error:
        print(f"ERRORE TOKENIZER: {error}")
        messages.pop()
        continue

    except APITimeoutError:
        print("ERRORE: Timeout del modello.")
        messages.pop()
        continue

    except APIConnectionError:
        print("ERRORE: Server non raggiungibile.")
        messages.pop()
        continue

    except APIStatusError as error:
        print(f"ERRORE API: {error.status_code}")
        messages.pop()
        continue

    if not answer:
        print("ERRORE: Risposta vuota.")
        messages.pop()
        continue

    try:
        save_turn(conversation_id, user_input, answer)

    except sqlite3.Error as error:
        print(f"ERRORE DATABASE: {error}")
        messages.pop()
        continue

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print(f"\nAI: {answer}\n")
