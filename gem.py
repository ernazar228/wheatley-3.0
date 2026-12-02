from dotenv import load_dotenv
from google import genai
from google.genai import types
import os
import time
import traceback

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if not key:
    raise ValueError("Не найден GEMINI_API_KEY в .env")

client = genai.Client(api_key=key)

print("Подключение к Gemini...")

try:
    start = time.perf_counter()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Привет! Представься как Уитли из Portal 2.",
        config=types.GenerateContentConfig(
            system_instruction="Ты Уитли из Portal 2. Отвечай на русском, с юмором.",
            thinking_config=types.ThinkingConfig(
                thinking_level="low"
            )
        )
    )

    print("\nОтвет Gemini:")
    print(response.text)

    print(f"\nВремя: {time.perf_counter() - start:.2f} сек")

except Exception:
    traceback.print_exc()