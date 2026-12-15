
# LLM Wiki

A modular, local-first AI engineering project designed to
progressively evolve from a conversational LLM client
into an agentic knowledge management system.

## Current Version: v0.4.0

### Implemented Features

- Local LLM inference through llama.cpp
- OpenAI-compatible API integration
- Persistent conversational memory using SQLite
- Multiple independent conversation sessions
- Conversation history recovery
- Dynamic context window management
- Native model tokenization
- Token budget enforcement
- Atomic database transactions and rollback
- API, tokenizer and database error handling
- Token usage monitoring

## Architecture

    llm-wiki/
    ├── main.py
    ├── llm_client.py
    ├── memory.py
    ├── context.py
    ├── tokenizer.py
    ├── requirements.txt
    ├── .env.example
    └── README.md

### Components

| Module | Responsibility |
|---|---|
| main.py | CLI and application orchestration |
| llm_client.py | LLM API communication |
| memory.py | SQLite persistence and transactions |
| context.py | Dynamic context management |
| tokenizer.py | Native token counting |

## Technology Stack

- Python
- SQLite
- OpenAI SDK
- HTTPX
- llama.cpp
- Qwen3 4B
- WSL2 / Linux
- Git and GitHub

## Installation

Clone the repository:

    git clone https://github.com/DDahryl/llm-wiki.git
    cd llm-wiki

Create a virtual environment:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Configure the environment:

    cp .env.example .env

Update the environment variables to match your local
LLM server and model.

Start llama.cpp with a compatible model and a context
window of at least 4096 tokens.

Run the application:

    python main.py

## Context Engineering

The application dynamically selects conversation history
according to the available token budget.

Current configuration:

- Context window: 4096 tokens
- Maximum output: 1024 tokens
- Safety margin: 256 tokens
- Input budget: 2816 tokens

The system preserves the system prompt and the current
user request while removing older conversation turns
from the active context when necessary.

The complete conversation remains stored in SQLite.

## Validation

Manual validation tests include:

- Persistent conversation recovery
- Independent conversation sessions
- Native tokenizer accuracy
- Context window overflow handling
- Atomic transaction rollback

Context stress test results:

| Metric | Result |
|---|---:|
| Original messages | 102 |
| Selected messages | 18 |
| Original tokens | 16260 |
| Selected tokens | 2630 |
| System prompt preserved | Yes |
| Current request preserved | Yes |

## Known Limitations

- Command-line interface only
- No cross-session semantic memory
- No conversation summarization
- No document ingestion or retrieval yet
- Repeated tokenization of long conversation histories
- Context management depends on llama.cpp endpoints

## Roadmap

- [x] AIENG-001 - LLM Client
- [x] AIENG-002 - Persistent Memory and Context Engineering
- [ ] AIENG-003 - Tool Calling
- [ ] AIENG-004 - Document Ingestion
- [ ] AIENG-005 - Retrieval-Augmented Generation
- [ ] AIENG-006 - LLM Wiki
- [ ] AIENG-007 - Agentic System
- [ ] AIENG-008 - Production Readiness

## Project Purpose

This project is a hands-on AI engineering laboratory
focused on understanding and implementing the core
components of modern agentic AI systems.
