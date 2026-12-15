
from tokenizer import count_message_tokens

CONTEXT_WINDOW = 4096
MAX_OUTPUT_TOKENS = 1024
SAFETY_MARGIN = 256

INPUT_BUDGET = (
    CONTEXT_WINDOW
    - MAX_OUTPUT_TOKENS
    - SAFETY_MARGIN
)


def build_context(messages, max_tokens=INPUT_BUDGET):

    system_messages = [
        message for message in messages
        if message["role"] == "system"
    ]

    conversation_messages = [
        message for message in messages
        if message["role"] != "system"
    ]

    while True:
        context = system_messages + conversation_messages

        token_count = count_message_tokens(context)

        if token_count <= max_tokens:
            return context, token_count

        if len(conversation_messages) <= 1:
            raise ValueError(
                "La richiesta supera il budget di token disponibile."
            )

        conversation_messages = conversation_messages[2:]
