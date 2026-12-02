import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wavfile

print("Доступные микрофоны:")
print(sd.query_devices())

print("\nЗапись начнётся через 3 секунды...")
sd.sleep(3000)

print("Говори что-нибудь в микрофон 5 секунд!")

audio = sd.rec(
    int(5 * 16000),
    samplerate=16000,
    channels=1,
    dtype="int16"
)

sd.wait()

volume = np.abs(audio.astype(np.int32)).mean()

print(f"\nУровень звука: {volume:.2f}")

wavfile.write("mic_test.wav", 16000, audio)

if volume < 30:
    print("Похоже, микрофон не получает звук.")
else:
    print("Звук получен! Запись сохранена в mic_test.wav")