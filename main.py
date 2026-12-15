
from llm_client import chat
from openai import APIConnectionError, APITimeoutError, APIStatusError

print("LLM Wiki Client v0.3")
print("Scrivi 'exit' per uscire.")
print("Scrivi 'reset' per azzerare la conversazione.\n")

SYSTEM_PROMPT = {
    "role": "system",
    "content": "Sei un assistente personale. Rispondi in italiano, in modo breve e diretto. /no_think"
}

messages = [SYSTEM_PROMPT]

while True:
    user_input = input("Tu: ").strip()

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "reset":
        messages = [SYSTEM_PROMPT]
        print("Conversazione azzerata.\n")
        continue

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    print("\nAI: Elaborazione in corso...")

    try:
        answer = chat(messages)

    except APITimeoutError:
        print("ERRORE: Timeout del modello.\n")
        messages.pop()
        continue

    except APIConnectionError:
        print("ERRORE: Server LLM non raggiungibile.\n")
        messages.pop()
        continue

    except APIStatusError as error:
        print(f"ERRORE API: {error.status_code}\n")
        messages.pop()
        continue

    if not answer:
        print("ERRORE: Risposta vuota.\n")
        messages.pop()
        continue

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print(f"\nAI: {answer}\n")
