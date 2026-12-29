
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST", "http://127.0.0.1:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL", "qwen3:1.7b"
)

LLM_TEMPERATURE = float(
    os.getenv("LLM_TEMPERATURE", "0.1")
)

LLM_TIMEOUT = float(
    os.getenv("LLM_TIMEOUT", "180")
)

LLM_MAX_TOKENS = int(
    os.getenv("LLM_MAX_TOKENS", "512")
)

LLM_CONTEXT_LENGTH = int(
    os.getenv("LLM_CONTEXT_LENGTH", "4096")
)
