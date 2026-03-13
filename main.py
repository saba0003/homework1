import os
import time
from dotenv import load_dotenv
from google import genai

# 1. Load your API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_3.1_FLASH_API_KEY")

# 2. Initialize the client
client = genai.Client(api_key=api_key)

# Models from your assignment (adjust if names vary in the future)
model_names = ["gemini-3-flash-preview", "gemini-3.1-flash-lite-preview"]

prompt = "If I have three apples and you take away two, how many apples do you have?"


def run_test(model_id):
    print(f"\n>>> Testing Model: {model_id}")

    start_tick = time.perf_counter()

    # Task 4: Call the API
    response = client.models.generate_content(model=model_id, contents=prompt)

    end_tick = time.perf_counter()

    # Metadata for Task 5
    latency_ms = int((end_tick - start_tick) * 1000)
    usage = response.usage_metadata

    # Task 4 & 5: Cost Calculation 
    # (Flash pricing: ~$0.10/1M input, $0.40/1M output)
    cost = (usage.prompt_token_count * 0.0000001) + (usage.candidates_token_count * 0.0000004)

    print(f"Response: {response.text.strip()}")
    print(f"Input Tokens: {usage.prompt_token_count}")
    print(f"Output Tokens: {usage.candidates_token_count}")
    print(f"Latency: {latency_ms}ms")
    print(f"Cost: ${cost:.7f}")

    return {
        "model": model_id,
        "input": usage.prompt_token_count,
        "output": usage.candidates_token_count,
        "total": usage.total_token_count,
        "latency": latency_ms,
        "cost": f"${cost:.7f}"
    }


# Execute tests
all_results = []
for name in model_names:
    try:
        all_results.append(run_test(name))
    except Exception as e:
        print(f"Error calling {name}: {e}")
