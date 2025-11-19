
# Настройка GPIO


from fake_gpio import GPIO
import sounddevice as sd
import queue, json
from vosk import Model, KaldiRecognizer
import RPi.GPIO as GPIO


# Настройка GPIO
GPIO.setmode(GPIO.BCM)  # Используем BCM-нумерацию
GPIO.setup(12, GPIO.OUT)


model_path = "vosk-model-spk-0.4"  # путь к папке с моделью
model = Model(model_path)
rec = KaldiRecognizer(model, 16000)
q = queue.Queue()

GPIO.setmode(GPIO.BCM)
GPIO.setup(12, GPIO.OUT)

def callback(indata, frames, time, status):
    q.put(bytes(indata))

with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("🎙 Говори: 'включи свет' или 'выключи свет'")
    while True:
        data = q.get()
        if rec.AcceptWaveform(data):
            text = json.loads(rec.Result())["text"]
            print("➡️ Ты сказал:", text)
            if "включи" in text:
                GPIO.output(12, 1)
            elif "выключи" in text:
                GPIO.output(12, 0)
