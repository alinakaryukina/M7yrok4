import random
import speech_recognition as sr
import scipy.io.wavfile as wav
import numpy as np
import sounddevice as sd
import time

sample_rate = 44100
duration = 4  # секунд записи
max_errors = 3
score = 0
errors = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]}

print("🎮 Добро пожаловать в игру «Говори правильно»!")
print("Выбери уровень сложности: easy / medium / hard")
level = input(">>> ").strip().lower()

while level not in words_by_level:
    print("❗ Уровень не найден. Попробуй ещё раз.")
    level = input(">>> ").strip().lower()


print(f"\n🟢 Уровень сложности: {level.capitalize()}")
print("🧠 Ты увидишь слово по-русски. Произнеси его перевод на английском.")
time.sleep(2)

recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print(f"\n📣 Слово: {word}")

    # 🎙️ Запись речи
    print("🎙️ Говори...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Запись завершена, распознаём...")
    

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="ru-RU")
        print("Ты сказал:", text)
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
    translator = Translator()
    translated = translator.translate(text, dest='en')  # здесь 'en' — это английский
    print("🌍 Перевод на английский:", translated.text)


     # Сравнение ответа
    if recognized == translation:
        score += 1
        print("✅ Верно! +1 очко")
    else:
        errors += 1
        print(f"❌ Неверно. Ожидалось: {translation}. Ошибок: {errors}/{max_errors}")

    if errors >= max_errors:
        print("\n💀 Игра окончена. Ты допустил 3 ошибки.")
        break

print((f"\n🏁 Конец игры. Твой счёт: {score}"))
  




