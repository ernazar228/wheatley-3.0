import os
import tempfile
import time
import requests
import sounddevice as sd
import scipy.io.wavfile as wavfile
import pygame

from dotenv import load_dotenv
from faster_whisper import WhisperModel

load_dotenv()

# Распознавание речи
print("Загрузка Whisper...")
whisper = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)

# Воспроизведение звука
pygame.mixer.init()

FISH_API_KEY = os.getenv("FISH_API_KEY")
FISH_REFERENCE_ID = os.getenv("FISH_VOICE_ID")


def listen():

    print("\nУитли слушает тебя...")
    print("Говори и нажми Enter, когда закончишь.")

    input()

    print("Запись...")

    audio_data = []

    def callback(indata, frames, time_info, status):
        audio_data.append(indata.copy())

    with sd.InputStream(
        samplerate=16000,
        channels=1,
        dtype="int16",
        callback=callback
    ):
        input("Нажми Enter, чтобы закончить запись...\n")

    if not audio_data:
        return ""

    import numpy as np

    audio = np.concatenate(audio_data, axis=0)

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as file:
        path = file.name

    wavfile.write(path, 16000, audio)

    segments, info = whisper.transcribe(
        path,
        beam_size=1,
        vad_filter=True
    )

    text = " ".join(segment.text for segment in segments).strip()

    os.remove(path)

    print("Ты сказал:", text)

    return text


def speak(text):

    if not FISH_API_KEY:
        print("Нет FISH_API_KEY")
        return

    print("\nУитли готовит голос...")

    start = time.perf_counter()

    response = requests.post(
        "https://api.fish.audio/v1/tts",
        headers={
            "Authorization": f"Bearer {FISH_API_KEY}",
            "Content-Type": "application/json",
            "model": "s2.1-pro-free"
        },
        json={
            "text": text,
            "reference_id": FISH_REFERENCE_ID,
            "format": "mp3"
        },
        timeout=120
    )

    print(f"Генерация голоса: {time.perf_counter() - start:.2f} сек")

    response.raise_for_status()

    with tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    ) as file:
        file.write(response.content)
        path = file.name

    pygame.mixer.music.load(path)
    duration = pygame.mixer.Sound(path).get_length()
    print(f"Длительность аудио: {duration:.2f} сек")

    start = time.perf_counter()
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    print(f"Воспроизведение: {time.perf_counter() - start:.2f} сек")

    pygame.mixer.music.unload()
    os.remove(path)