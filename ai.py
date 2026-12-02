import os
import time

import os

if os.path.exists(".env"):
    with open(".env", "r") as file:
        for line in file:
            if "=" in line and not line.strip().startswith("#"):
                key, value = line.strip().split("=", 1)
                os.environ[key] = value

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

FISH_API_KEY=sk-fish-zD41MLdxTrEUdCiO7iE0F-h0nyvEWKeuP1mAcom5Jw0
FISH_VOICE_ID=ca7df6db1c1c44a5bb45bd4818cc8ee7

def ask_wheatley(message):

    for attempt in range(3):
        try:
            start = time.perf_counter()

            response = client.models.generate_content(
                model=MODEL,
                contents=message,
                config=types.GenerateContentConfig(
                    system_instruction=WHEATLEY_PERSONALITY,
                    max_output_tokens=150
                )
            )

            elapsed = time.perf_counter() - start
            answer = response.text or "Э-э... Кажется, я потерял мысль."

            return answer, elapsed

        except Exception as error:
            print(f"Ошибка Gemini (попытка {attempt + 1}/3): {error}")

            if attempt == 2:
                raise

            time.sleep(2)


    elapsed = time.perf_counter() - start

    answer = response.text or "Э-э... Кажется, я потерял мысль."

    return answer, elapsed