
import time
from ollama import Client

client = Client(
    host="http://127.0.0.1:11434",
    timeout=180
)

for i in range(3):

    start = time.perf_counter()

    response = client.chat(
        model="qwen3:1.7b",
        messages=[
            {
                "role": "user",
                "content": (
                    "Explain database connection "
                    "timeout in two sentences."
                )
            }
        ],
        think=False,
        stream=False,
        keep_alive="15m",
        options={
            "temperature": 0.1,
            "num_predict": 128,
            "num_ctx": 4096
        }
    )

    elapsed = time.perf_counter() - start

    tokens = response.eval_count or 0
    duration = (response.eval_duration or 0) / 1e9

    speed = tokens / duration if duration else 0

    print(f"\nRun: {i + 1}")
    print(f"Latency: {elapsed:.2f} seconds")
    print(f"Generated tokens: {tokens}")
    print(f"Speed: {speed:.2f} tokens/sec")
    print(
        f"Model loading: "
        f"{(response.load_duration or 0)/1e9:.2f}s"
    )
    print(f"Response: {response.message.content}")
