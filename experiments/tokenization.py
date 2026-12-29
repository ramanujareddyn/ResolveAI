import os
from pathlib import Path

import tiktoken

# Keep the tokenizer data inside the project so the script works in a new
# terminal without requiring a temporary environment variable.
cache_dir = Path(__file__).resolve().parents[1] / ".cache" / "tiktoken"
os.environ.setdefault("TIKTOKEN_CACHE_DIR", str(cache_dir))

encoding = tiktoken.get_encoding("cl100k_base")

text = "Database connection failed due to timeout."

tokens = encoding.encode(text)

print("Original text:", text)
print("Token IDs:", tokens)
print("Token count:", len(tokens))

for token in tokens:
    print(token, encoding.decode_single_token_bytes(token))

decoded = encoding.decode(tokens)

print("Decoded text:", decoded)
