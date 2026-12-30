import os
import time
from dotenv import load_dotenv
from google import genai

print("[1] Starting Gemini connection test...")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

print("[2] API key loaded successfully.")

client = genai.Client(api_key=api_key)

print("[3] Gemini client initialized.")

for attempt in range(3):
    try:
        print(f"[4] Sending request (attempt {attempt + 1}/3)...")

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents="Reply with: Gemini connection successful!"
        )

        print("\n[5] Response received!")
        print(response.text)
        break

    except Exception as error:
        print(f"\n[ERROR] {type(error).__name__}: {error}")

        if attempt < 2:
            wait_time = 2 ** (attempt + 1)
            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
        else:
            print("All retry attempts failed.")
